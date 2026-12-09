---
title: 'gcloud-filestore-no-backups: Filestore Instance Not Using On-Demand Backup'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-filestore
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-backups.yaml
biupoc_url: https://poc.biu.life/ti/jKzr_aRmLbLTFcbPglL5G8SstoqN14HmDup6u37_sohdttljFQFrS8agWW5pgBStfdGcflZ_u0FPXpFTclzWr88phGcjh3FRKRzLIt5KFZjmX5D6fu5M0FU
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/Filestore/backup-and-restore.html
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/filestore/docs/backups
- https://docs.cloud.google.com/filestore/docs/backups-enhanced
- https://cloud.google.com/blog/products/storage-data-transfer/introducing-filestore-backups
- https://oneuptime.com/blog/post/2026-02-17-how-to-create-and-restore-backups-for-google-cloud-filestore-instances/view
- https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/filestore/filestore-instance-backup
---

# gcloud-filestore-no-backups: Filestore Instance Not Using On-Demand Backup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jKzr_aRmLbLTFcbPglL5G8SstoqN14HmDup6u37_sohdttljFQFrS8agWW5pgBStfdGcflZ_u0FPXpFTclzWr88phGcjh3FRKRzLIt5KFZjmX5D6fu5M0FU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-filestore
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that on-demand backup and restore functionality is in use for your Google Cloud Filestore instances to ensure data protection, disaster recovery, and regulatory compliance. The backup and restore process does not consume provisioned capacity and has no impact on the performance and availability of your Filestore applications.

## PoC

```yaml
id: gcloud-filestore-no-backups

info:
  name: Filestore Instance Not Using On-Demand Backup
  author: princechaddha
  severity: high
  description: |
    Ensure that on-demand backup and restore functionality is in use for your Google Cloud Filestore instances to ensure data protection, disaster recovery, and regulatory compliance. The backup and restore process does not consume provisioned capacity and has no impact on the performance and availability of your Filestore applications.
  impact: |
    Without backups, data loss from accidental deletion, corruption, or disaster events could lead to extended application downtime and inability to recover critical data.
  remediation: |
    Create on-demand backups for your Filestore instances using the 'gcloud filestore backups create' command or through the Google Cloud Console. Configure regular backup schedules to ensure point-in-time recovery capabilities.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Filestore/backup-and-restore.html
    - https://cloud.google.com/filestore/docs/backup-restore
  tags: cloud,devops,gcp,gcloud,filestore,security,backup,disaster-recovery,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
      set("zone", instance.zone)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud filestore instances list --project $projectId --format="json"

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud filestore backups list --project $projectId --format="json" --filter='"sourceInstance":"$instanceName"'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"Filestore instance " + instanceName + " in project " + projectId + " has no backups configured for data protection and disaster recovery"'
# digest: 4b0a0048304602210099362bbd987d58593729ab1de3e9c1a78816637d818bfbee6e7dced0f4867579022100f118e76f422b5701c21a05b147797f03c199b52056177b08e18d97911c1ca409:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-filestore-no-backups-filestore-instance-not-using-on-demand-backup.yaml`](../../pocs/2025/2025_gcloud-filestore-no-backups-filestore-instance-not-using-on-demand-backup.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-no-backups.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/Filestore/backup-and-restore.html
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/filestore/docs/backups
- https://docs.cloud.google.com/filestore/docs/backups-enhanced
- https://cloud.google.com/blog/products/storage-data-transfer/introducing-filestore-backups
- https://oneuptime.com/blog/post/2026-02-17-how-to-create-and-restore-backups-for-google-cloud-filestore-instances/view
- https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/filestore/filestore-instance-backup
