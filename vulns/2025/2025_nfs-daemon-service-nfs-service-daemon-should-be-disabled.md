---
title: 'nfs-daemon-service: NFS Service Daemon Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: nfs daemon service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/nfs-daemon-service.yaml
biupoc_url: https://poc.biu.life/ti/yXRG0RHLVkxEr4SeMP3wTQbYofyjwya2RLV77IgX3E8EBbRVLSetUlCtjJv7oCnMlyEs6eXFekpV-4khy9XQiJOM9vyvzPCo
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/DISA_STIG_MacOSX_10.9_v1r2.audit:745167b78fcb3df582fa5f73e9fc9311
- https://forums.linuxmint.com/viewtopic.php?t=236665
- https://www.ibm.com/support/pages/ibm-aix-how-disable-nfsv4-daemons-nfs-group-startup
- https://docs.oracle.com/cd/E19455-01/806-0916/rfsadmin-72/index.html
- https://www.cyberciti.biz/faq/debian-ubuntu-linux-disable-remove-nfs-services-daemons/
- https://adaptivesupport.amd.com/s/question/0D52E00006hpSAwSAM/supported-method-to-disable-nfs-server?language=en_US
- https://man7.org/linux/man-pages/man7/nfs.systemd.7.html
- https://www.tenable.com/audits/items/DISA_STIG_MacOSX_10.9_v1r2.audit:b93eced8049f900100ab083bcb8e7bfc
- https://brainly.com/question/40288697
---

# nfs-daemon-service: NFS Service Daemon Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yXRG0RHLVkxEr4SeMP3wTQbYofyjwya2RLV77IgX3E8EBbRVLSetUlCtjJv7oCnMlyEs6eXFekpV-4khy9XQiJOM9vyvzPCo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nfs daemon service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Assessed the status of the NFS service daemon. A running NFS service may expose the system to unauthorized access, modification, or deletion of files; it is recommended to disable the daemon when not explicitly required.

## PoC

```yaml
id: nfs-daemon-service

info:
  name: NFS Service Daemon Should Be Disabled
  author: songyaeji
  severity: high
  description: |
     Assessed the status of the NFS service daemon. A running NFS service may expose the system to unauthorized access, modification, or deletion of files; it is recommended to disable the daemon when not explicitly required.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if command -v systemctl >/dev/null 2>&1; then
        if systemctl is-active --quiet nfs-server; then
          echo "[VULNERABLE] NFS service is active (systemd nfs-server is running)"
        else
          echo "[SAFE] NFS service is not running"
        fi
      else
        if ps -ef | grep -v grep | grep -q nfsd; then
          echo "[VULNERABLE] NFS service is active (nfsd is running)"
        else
          echo "[SAFE] NFS service is not running"
        fi
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 490a0046304402202e365f52032e4d73bd77139c21b39a53cde40c7ccfcadc601d7838be496b568702205752a5bedecd1cdfe538de1f56707780e86398de4153e89ba87a4a2d5ca82f11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nfs-daemon-service-nfs-service-daemon-should-be-disabled.yaml`](../../pocs/2025/2025_nfs-daemon-service-nfs-service-daemon-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/nfs-daemon-service.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/DISA_STIG_MacOSX_10.9_v1r2.audit:745167b78fcb3df582fa5f73e9fc9311
- https://forums.linuxmint.com/viewtopic.php?t=236665
- https://www.ibm.com/support/pages/ibm-aix-how-disable-nfsv4-daemons-nfs-group-startup
- https://docs.oracle.com/cd/E19455-01/806-0916/rfsadmin-72/index.html
- https://www.cyberciti.biz/faq/debian-ubuntu-linux-disable-remove-nfs-services-daemons/
- https://adaptivesupport.amd.com/s/question/0D52E00006hpSAwSAM/supported-method-to-disable-nfs-server?language=en_US
- https://man7.org/linux/man-pages/man7/nfs.systemd.7.html
- https://www.tenable.com/audits/items/DISA_STIG_MacOSX_10.9_v1r2.audit:b93eced8049f900100ab083bcb8e7bfc
- https://brainly.com/question/40288697
