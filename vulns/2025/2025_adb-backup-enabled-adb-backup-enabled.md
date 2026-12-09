---
title: 'adb-backup-enabled: ADB Backup Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ADB Backup Enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/adb-backup-enabled.yaml
biupoc_url: https://poc.biu.life/ti/_ihCv7W68HbITVkiRorSXTcig5InPmv22xZSy_ySqRLWv6aln5unAuqUEVoTeGhvCnE1xbP_
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/adb-backup-enabled.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/adb-backup-enabled.yaml
- https://xdaforums.com/t/guide-how-to-enable-adb-backup-for-any-app-changing-android-allowbackup.3495117/
- https://mas.owasp.org/MASTG-KNOW-0050/
- https://android.stackexchange.com/questions/255842/adb-backups-save-no-data
- https://github.com/eviabs/Android-Backup-and-Restore-Guide/blob/master/Android%20Backup%20and%20Restore%20Guide.md
- https://medium.com/@umairnehri9747/mass-scanning-android-malware-samples-52d4816a8f91
- https://forensic.manuals.mobiledit.com/MM/adb-backup
- https://xdaforums.com/t/tool-whatsapp-key-db-extractor-crypt6-12-non-root-updated-october-2016.2770982/page-38
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
---

# adb-backup-enabled: ADB Backup Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_ihCv7W68HbITVkiRorSXTcig5InPmv22xZSy_ySqRLWv6aln5unAuqUEVoTeGhvCnE1xbP_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ADB Backup Enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ADB Backup is enabled, which allows the backup and restore of an app's private data.

## PoC

```yaml
id: adb-backup-enabled

info:
  name: ADB Backup Enabled
  author: gaurang
  severity: low
  description: ADB Backup is enabled, which allows the backup and restore of an app's private data.
  remediation: Ensure proper access or disable completely.
  reference:
    - https://adb-backup.com/
  classification:
    cwe-id: CWE-200
  tags: android,file,adb

file:
  - extensions:
      - all
    matchers:
      - type: word
        words:
          - "android:allowBackup=\"true\""
# digest: 4b0a00483046022100a9484460c27fff828435151cc04781a80e657a31895ba5fb6b3f5d5fb85fc603022100e203d7953ac7e51c789029da37ce267d360c24d1c1705543b15bb72142f0d237:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_adb-backup-enabled-adb-backup-enabled.yaml`](../../pocs/2025/2025_adb-backup-enabled-adb-backup-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/android/adb-backup-enabled.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/adb-backup-enabled.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/adb-backup-enabled.yaml
- https://xdaforums.com/t/guide-how-to-enable-adb-backup-for-any-app-changing-android-allowbackup.3495117/
- https://mas.owasp.org/MASTG-KNOW-0050/
- https://android.stackexchange.com/questions/255842/adb-backups-save-no-data
- https://github.com/eviabs/Android-Backup-and-Restore-Guide/blob/master/Android%20Backup%20and%20Restore%20Guide.md
- https://medium.com/@umairnehri9747/mass-scanning-android-malware-samples-52d4816a8f91
- https://forensic.manuals.mobiledit.com/MM/adb-backup
- https://xdaforums.com/t/tool-whatsapp-key-db-extractor-crypt6-12-non-root-updated-october-2016.2770982/page-38
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
