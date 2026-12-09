---
title: 'allow-unencrypted-ftp: Allow Unencrypted FTP'
cve: ''
severity: 高危
type: ''
vendor: ''
product: allow unencrypted ftp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/allow-unencrypted-ftp.yaml
biupoc_url: https://poc.biu.life/ti/vrXeYNre-s1AMcB2az8KontD4-9Nw-nBqx-FwtuKvNOg8YgHy4KlxJrN_pcp7evXg4XmVHrOkS_L
references:
- https://support.cerberusftp.com/hc/en-us/articles/202639359-Configuring-the-Cerberus-FTP-server-to-allow-unencrypted-FTP-connections
- https://www.files.com/docs/services/ftp-and-ftps/enabling-plain-unencrypted-insecure-ftp
- https://support.box.com/hc/en-us/articles/21886969466259-Unencrypted-FTP-end-of-life-EOL-notice
- https://www.reddit.com/r/qnap/comments/12qvk9e/how_relatively_safe_is_this_unencrypted_ftp_setup/
- https://security.stackexchange.com/questions/98488/unencrypted-ftp-to-transfer-encrypted-data-okay-if-ip-restricted
- https://www.binadox.com/blog/binadox-article-enable-ftps-only/
- https://support.docuware.com/en-us/knowledgebase/article/KBA-36800
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-server_security-securing_ftp
- https://security.stackexchange.com/questions/191900/how-insecure-is-ftp
- https://forum.filezilla-project.org/viewtopic.php?style=5&t=34750&p=129199
---

# allow-unencrypted-ftp: Allow Unencrypted FTP

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vrXeYNre-s1AMcB2az8KontD4-9Nw-nBqx-FwtuKvNOg8YgHy4KlxJrN_pcp7evXg4XmVHrOkS_L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：allow unencrypted ftp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if the FTP server allows unencrypted connections, which can expose sensitive data.

## PoC

```yaml
id: allow-unencrypted-ftp

info:
  name: Allow Unencrypted FTP
  author: princechaddha
  severity: high
  description: Verifies if the FTP server allows unencrypted connections, which can expose sensitive data.
  impact: |
    Allowing unencrypted FTP can expose credentials and data to attackers during transmission.
  remediation: |
    Configure FTP to require encrypted connections using SSL/TLS.
  tags: ftp,windows,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      Get-WebConfiguration -Filter system.ftpServer/security/authentication/basicAuthentication -PSPath IIS:\ -ErrorAction SilentlyContinue

    matchers:
      - type: word
        words:
          - "Deny"
# digest: 4b0a00483046022100deef8a92ef7f7064105d145b4e138bfacf1e7a3e7fa2a078b157b8eb845e68f40221009c887387b48f5607ccf95488e7fc5206c394f9b34a82eda329da1ab4bf955029:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_allow-unencrypted-ftp-allow-unencrypted-ftp.yaml`](../../pocs/2025/2025_allow-unencrypted-ftp-allow-unencrypted-ftp.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/allow-unencrypted-ftp.yaml
- https://support.cerberusftp.com/hc/en-us/articles/202639359-Configuring-the-Cerberus-FTP-server-to-allow-unencrypted-FTP-connections
- https://www.files.com/docs/services/ftp-and-ftps/enabling-plain-unencrypted-insecure-ftp
- https://support.box.com/hc/en-us/articles/21886969466259-Unencrypted-FTP-end-of-life-EOL-notice
- https://www.reddit.com/r/qnap/comments/12qvk9e/how_relatively_safe_is_this_unencrypted_ftp_setup/
- https://security.stackexchange.com/questions/98488/unencrypted-ftp-to-transfer-encrypted-data-okay-if-ip-restricted
- https://www.binadox.com/blog/binadox-article-enable-ftps-only/
- https://support.docuware.com/en-us/knowledgebase/article/KBA-36800
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-server_security-securing_ftp
- https://security.stackexchange.com/questions/191900/how-insecure-is-ftp
- https://forum.filezilla-project.org/viewtopic.php?style=5&t=34750&p=129199
