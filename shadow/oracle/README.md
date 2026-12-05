# Pinned monolith observations

The two sealed v1 traces were recorded with the original native Carbon Blue `_destiny.so` built from commit `10eaed5fdd4f4e95d92a0936897f8476d242b580`. The library's SHA-256 was `3df8880dd1880d608b7400226c61716ecc962a831641037aa8077a96dff9054e`. It exposed the original `Ballpark.Evolve()` and preceded the fixed-tick worker entry point.

CI checks the declared input against each trace and compares the current reference and candidate independently against the pinned observations. Freshly recorded traces are available for diagnosis.

Keep the pinned traces when implementation behavior is meant to stay compatible. Update an oracle only for a reviewed change to the expected behavior or input scenario. Capture the change from an independently approved monolith reference, keep the full NDJSON precision and seal, and record the source revision in the capture header. Include the expected state or command differences in the review.
