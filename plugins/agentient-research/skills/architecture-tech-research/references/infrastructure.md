# Infrastructure — research source map

This is a research-routing map, not a dated factual snapshot. Resolve the
accepted platform and current primary sources at run time.

Covers: cloud platforms, compute, networking, IaC, storage, DR/backup.

## Primary sources to check first

- When the accepted architecture identifies Google Cloud as the primary
  platform, start with the current Google Cloud Architecture Center and
  Well-Architected Framework.
- Use the current AWS or Azure Well-Architected guidance for those platforms,
  for an explicitly multi-cloud scope, or for a requested comparison.
- IaC tool vendor docs directly (Terraform Registry + HashiCorp best-practices
  guides, Pulumi docs) over third-party tutorials.
- CNCF landscape and project docs for anything container/orchestration-related.
- Current cloud-provider status and incident-history pages; production
  limitations often appear in postmortems before architecture guidance.

## Common pitfall categories

- Quotas and service limits discovered at scale, not in design review.
- Region/zone failure assumptions that don't match the provider's actual SLA
  boundaries.
- Cost surprises from data egress, cross-region traffic, or idle reserved
  capacity.
- IAM over-permissioning on service accounts, especially ones created early
  and never revisited.
- DR/backup that exists on paper but has never been restore-tested.
- Lift-and-shift architectures that inherit on-prem assumptions instead of
  being re-architected for cloud-native elasticity.
