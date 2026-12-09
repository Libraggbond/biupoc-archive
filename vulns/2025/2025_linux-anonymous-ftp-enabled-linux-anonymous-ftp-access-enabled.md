---
title: 'linux-anonymous-ftp-enabled: Linux Anonymous FTP Access Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-anonymous-ftp-enabled.yaml
biupoc_url: https://poc.biu.life/ti/SKxzQyQu4d3WWcs-y0bjdw2TK17de4GWy6hliWkyYkDTmX4z80SnNBFKMp7b9T5_T_G9H8nx5dSoYGPB6Tdt-XObY9qOQUay3LE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/linux/linux-anonymous-ftp-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-securing_ftp-anonymous_access
- https://www.tenable.com/plugins/nessus/10079
- https://medium.com/@joddsinghs89/anonymous-ftp-to-root-a-complete-linux-privilege-escalation-walkthrough-6115d7a871a6
- https://www.bu.edu/tech/about/security-resources/bestpractice/ftp/
- https://servercomputing.blogspot.com/2012/03/enable-disable-anonymous-access-vsftpd.html
- https://newnet-support.kayako.com/article/8228
---

# linux-anonymous-ftp-enabled: Linux Anonymous FTP Access Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SKxzQyQu4d3WWcs-y0bjdw2TK17de4GWy6hliWkyYkDTmX4z80SnNBFKMp7b9T5_T_G9H8nx5dSoYGPB6Tdt-XObY9qOQUay3LE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FTP account allows malicious users to exploit it to log in anonymously and write to directories, potentially gaining unauthorized access or executing local exploits.This template checks for signs of anonymous FTP being enabled via /etc/passwd, vsFTPD, or ProFTPD configuration files.

## PoC

```yaml
id: linux-anonymous-ftp-enabled

info:
  name: Linux Anonymous FTP Access Enabled
  author: songyaeji
  severity: high
  description: |
    FTP account allows malicious users to exploit it to log in anonymously and write to directories, potentially gaining unauthorized access or executing local exploits.This template checks for signs of anonymous FTP being enabled via /etc/passwd, vsFTPD, or ProFTPD configuration files.
  reference:
    - https://isms.kisa.or.kr
  metadata:
    verified: true
  tags: linux,local,kisa,audit,ftp,anonymous,local

self-contained: true

code:
  - engine:
      - bash
    source: |
      if grep -q -E '^ftp:' /etc/passwd; then
          echo "[VULNERABLE] FTP user exists in /etc/passwd"
      else
          echo "[SAFE] No FTP user found in /etc/passwd"
      fi

      # Check vsftpd anonymous login
      if grep -q -i 'anonymous_enable.*yes' /etc/vsftpd/vsftpd.conf 2>/dev/null; then
          echo "[VULNERABLE] anonymous_enable=YES in vsftpd.conf"
      else
          echo "[SAFE] Anonymous login disabled in vsftpd.conf"
      fi

      # Check proftpd anonymous login
      if grep -q -i 'UserAlias.*anonymous' /etc/proftpd/proftpd.conf 2>/dev/null; then
          echo "[VULNERABLE] UserAlias anonymous in proftpd.conf"
      else
          echo "[SAFE] Anonymous login disabled in proftpd.conf"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4a0a00473045022055559b14fc854e4092076348e8112d3c5de9cc61c672ae22a6c3c0338bb8297d022100b710a746d9e1137f08fe0e7a9598b87866051c238f885376e2c0ab28d57fe15a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-anonymous-ftp-enabled-linux-anonymous-ftp-access-enabled.yaml`](../../pocs/2025/2025_linux-anonymous-ftp-enabled-linux-anonymous-ftp-access-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-anonymous-ftp-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/linux/linux-anonymous-ftp-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-securing_ftp-anonymous_access
- https://www.tenable.com/plugins/nessus/10079
- https://medium.com/@joddsinghs89/anonymous-ftp-to-root-a-complete-linux-privilege-escalation-walkthrough-6115d7a871a6
- https://www.bu.edu/tech/about/security-resources/bestpractice/ftp/
- https://servercomputing.blogspot.com/2012/03/enable-disable-anonymous-access-vsftpd.html
- https://newnet-support.kayako.com/article/8228
