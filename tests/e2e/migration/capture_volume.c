/* A disposable FUSE3 backing directory for external capture-writer fault injection. */
#define FUSE_USE_VERSION 31
#define _GNU_SOURCE
#include <fuse3/fuse.h>
#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static const char *backing;
static const char *controls;

static int local(char out[PATH_MAX], const char *path) {
    return snprintf(out, PATH_MAX, "%s%s", backing, path) < PATH_MAX ? 0 : -ENAMETOOLONG;
}

/* Rules apply to one capture directory. The control and event files are on a different volume. */
static int fault(const char *path, const char *operation) {
    char name[64], rule[PATH_MAX], events[PATH_MAX], selected[32], action[32];
    if (sscanf(path, "/%63[a-zA-Z0-9]/", name) != 1)
        return 0;
    if (snprintf(rule, sizeof(rule), "%s/%s.arm", controls, name) >= (int)sizeof(rule) ||
        snprintf(events, sizeof(events), "%s/%s.events", controls, name) >= (int)sizeof(events))
        return -ENAMETOOLONG;
    FILE *input = fopen(rule, "r");
    if (!input)
        return 0;
    int fields = fscanf(input, "%31s %31s", selected, action);
    fclose(input);
    if (fields != 2 || strcmp(selected, operation) != 0)
        return 0;
    FILE *log = fopen(events, "a");
    if (!log)
        return -errno;
    fprintf(log, "%s %s\n", operation, action);
    fclose(log);
    if (strcmp(action, "block") == 0) {
        while (access(rule, F_OK) == 0)
            usleep(10000);
        return 0;
    }
    return strcmp(action, "ENOSPC") == 0 ? -ENOSPC : -EIO;
}

static int stat_node(const char *path, struct stat *st, struct fuse_file_info *fi) {
    char host[PATH_MAX];
    if (local(host, path)) return -ENAMETOOLONG;
    return lstat(host, st) == 0 ? 0 : -errno;
}

static int list_dir(const char *path, void *data, fuse_fill_dir_t fill, off_t offset,
                    struct fuse_file_info *fi, enum fuse_readdir_flags flags) {
    char host[PATH_MAX];
    if (local(host, path)) return -ENAMETOOLONG;
    DIR *dir = opendir(host);
    if (!dir) return -errno;
    struct dirent *entry;
    while ((entry = readdir(dir)) != NULL) {
        if (fill(data, entry->d_name, NULL, 0, 0)) break;
    }
    closedir(dir);
    return 0;
}

static int make_dir(const char *path, mode_t mode) {
    char host[PATH_MAX];
    if (local(host, path)) return -ENAMETOOLONG;
    return mkdir(host, mode) == 0 ? 0 : -errno;
}

static int make_file(const char *path, mode_t mode, struct fuse_file_info *fi) {
    char host[PATH_MAX];
    int err = fault(path, "create");
    if (err) return err;
    if (local(host, path)) return -ENAMETOOLONG;
    int fd = open(host, fi->flags, mode);
    if (fd < 0) return -errno;
    fi->fh = fd;
    fi->direct_io = 1;
    return 0;
}

static int open_file(const char *path, struct fuse_file_info *fi) {
    char host[PATH_MAX];
    if (local(host, path)) return -ENAMETOOLONG;
    int fd = open(host, fi->flags);
    if (fd < 0) return -errno;
    fi->fh = fd;
    fi->direct_io = 1;
    return 0;
}

static int close_file(const char *path, struct fuse_file_info *fi) {
    return close((int)fi->fh) == 0 ? 0 : -errno;
}

static int read_file(const char *path, char *bytes, size_t size, off_t pos,
                     struct fuse_file_info *fi) {
    ssize_t n = pread((int)fi->fh, bytes, size, pos);
    return n >= 0 ? (int)n : -errno;
}

static int write_file(const char *path, const char *bytes, size_t size, off_t pos,
                      struct fuse_file_info *fi) {
    int err = fault(path, "write");
    if (err) return err;
    ssize_t n = pwrite((int)fi->fh, bytes, size, pos);
    return n >= 0 ? (int)n : -errno;
}

static int sync_file(const char *path, int only_data, struct fuse_file_info *fi) {
    int err = fault(path, "fsync");
    if (err) return err;
    return fsync((int)fi->fh) == 0 ? 0 : -errno;
}

static int link_file(const char *old_path, const char *new_path) {
    char src[PATH_MAX], dst[PATH_MAX];
    if (local(src, old_path) || local(dst, new_path)) return -ENAMETOOLONG;
    return link(src, dst) == 0 ? 0 : -errno;
}

static int remove_file(const char *path) {
    char host[PATH_MAX];
    if (local(host, path)) return -ENAMETOOLONG;
    return unlink(host) == 0 ? 0 : -errno;
}

int main(int argc, char **argv) {
    if (argc != 4) return 2;
    backing = argv[1];
    controls = argv[2];
    char *args[] = {argv[0], "-f", "-o", "default_permissions", argv[3], NULL};
    struct fuse_operations ops = {
        .getattr=stat_node, .readdir=list_dir, .mkdir=make_dir, .create=make_file,
        .open=open_file, .release=close_file, .read=read_file, .write=write_file,
        .fsync=sync_file, .unlink=remove_file, .link=link_file,
    };
    return fuse_main(5, args, &ops, NULL);
}
