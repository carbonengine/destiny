//! Carbon application identity and authorization. Transport adapters supply the
//! two metadata fields emitted by monolith_grpc::client::Metadata.
use crate::error::{Code, Error, Result};
use serde::Deserialize;
use std::{collections::HashSet, path::Path};
use subtle::ConstantTimeEq;

#[derive(Clone, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Credential {
    principal: String,
    authorization: String,
    #[serde(default)]
    application_instance_uuid: Option<String>,
    capabilities: HashSet<String>,
}

#[derive(Clone)]
pub struct Carbon(Vec<Credential>);

impl Carbon {
    pub fn from_file(path: &Path) -> anyhow::Result<Self> {
        let entries: Vec<Credential> = serde_json::from_slice(&std::fs::read(path)?)?;
        let mut tokens = HashSet::new();
        anyhow::ensure!(!entries.is_empty(), "empty Carbon credentials");
        for entry in &entries {
            anyhow::ensure!(
                !entry.principal.is_empty()
                    && !entry.authorization.is_empty()
                    && !entry.capabilities.is_empty()
                    && tokens.insert(&entry.authorization),
                "invalid or duplicate Carbon credential"
            );
        }
        Ok(Self(entries))
    }

    pub fn authorize(
        &self,
        token: Option<&str>,
        instance: Option<&str>,
        capability: &str,
    ) -> Result<&str> {
        let entry = token
            .and_then(|token| {
                self.0.iter().find(|entry| {
                    bool::from(token.as_bytes().ct_eq(entry.authorization.as_bytes()))
                        && entry
                            .application_instance_uuid
                            .as_deref()
                            .is_none_or(|id| Some(id) == instance)
                })
            })
            .ok_or_else(|| {
                Error::new(Code::Unauthenticated, "valid Carbon credentials required")
            })?;
        if !entry.capabilities.contains(capability) {
            return Err(Error::new(
                Code::PermissionDenied,
                "credential lacks the required capability",
            ));
        }
        Ok(&entry.principal)
    }
}
