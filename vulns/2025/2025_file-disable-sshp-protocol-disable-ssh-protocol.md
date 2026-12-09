---
title: 'file-disable-sshp-protocol: Disable SSH Protocol'
cve: ''
severity: ''
type: ''
vendor: ''
product: file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-ssh-protocol.yaml
biupoc_url: https://poc.biu.life/ti/XxlTt-kclddlR5prs7q-9BhdxXcTFYqymJJbnEnmm5g0EV8PncKxcioUWBjV5Ahrcy-_aZiMuEcnBWajnA
references:
- https://secureshell.securityfocus.narkive.com/0UrjYMPn/disable-openssh-protocol-version-1
- https://access.redhat.com/articles/2632
- https://access.redhat.com/solutions/749223
- https://www.ibm.com/support/pages/how-disable-ssh-version-1-and-enable-version-2
- https://community.hpe.com/t5/bladesystem-general/ssh-protocol-disabled/td-p/4555924
- https://fosswire.com/post/2008/01/bullet-proof-your-server-2-ssh/
- https://www.baeldung.com/linux/allow-sftp-disable-ssh
- https://serverfault.com/questions/28858/is-it-possible-to-prevent-scp-while-still-allowing-ssh-access
- https://github.com/git-lfs/git-lfs/discussions/5133
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.9.1.audit:f098b381702a085b51cf7428739116fa
---

# file-disable-sshp-protocol: Disable SSH Protocol

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XxlTt-kclddlR5prs7q-9BhdxXcTFYqymJJbnEnmm5g0EV8PncKxcioUWBjV5Ahrcy-_aZiMuEcnBWajnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Using SSH Protocol 1 is insecure as it lacks strong encryption and integrity checks, making it vulnerable to man-in-the-middle attacks, session hijacking, and other exploits. It is recommended to use SSH Protocol 2 for enhanced security.

## PoC

```yaml
id: file-disable-sshp-protocol

info:
  name: Disable SSH Protocol
  author: pussycat0x
  severity: unknown
  description: |
    Using SSH Protocol 1 is insecure as it lacks strong encryption and integrity checks, making it vulnerable to man-in-the-middle attacks, session hijacking, and other exploits. It is recommended to use SSH Protocol 2 for enhanced security.
  remediation: |
    Set Protocol 2 in /etc/ssh/sshd_config to disable SSH Protocol 1 and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.ktchost.com/blog/enable-ssh-protocol-2/
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "# This is the sshd server system-wide configuration file"

      - type: word
        words:
          - "Protocol 2"
        negative: true
# digest: 4b0a00483046022100df321d349e00834fe6ee106774d32184d6aeec1c921f5c7bbbe76fe436bbf86202210098eb1f0ac12461bbda59911610b7fec2f6a87c5f808390253ae4aa05b52a8012:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-sshp-protocol-disable-ssh-protocol.yaml`](../../pocs/2025/2025_file-disable-sshp-protocol-disable-ssh-protocol.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-ssh-protocol.yaml
- https://secureshell.securityfocus.narkive.com/0UrjYMPn/disable-openssh-protocol-version-1
- https://access.redhat.com/articles/2632
- https://access.redhat.com/solutions/749223
- https://www.ibm.com/support/pages/how-disable-ssh-version-1-and-enable-version-2
- https://community.hpe.com/t5/bladesystem-general/ssh-protocol-disabled/td-p/4555924
- https://fosswire.com/post/2008/01/bullet-proof-your-server-2-ssh/
- https://www.baeldung.com/linux/allow-sftp-disable-ssh
- https://serverfault.com/questions/28858/is-it-possible-to-prevent-scp-while-still-allowing-ssh-access
- https://github.com/git-lfs/git-lfs/discussions/5133
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.9.1.audit:f098b381702a085b51cf7428739116fa
