---
title: 'ftp-anonymous-login: FTP Anonymous Login'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ftp anonymous login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/default-login/ftp-anonymous-login.yaml
biupoc_url: https://poc.biu.life/ti/xo1Vo4XfNompJTuq5MuOkTsYtcndH3LnRAS94EDCXSFVjXr5KjcBSdIo3Ma0ExHXsGqs5Opxcg
references:
- https://www.techtarget.com/whatis/definition/anonymous-FTP-File-Transfer-Protocol
- https://hackviser.com/tactics/pentesting/services/ftp
- https://learn.microsoft.com/en-us/iis/configuration/system.applicationhost/sites/site/ftpserver/security/authentication/anonymousauthentication
- https://www.tenable.com/plugins/nessus/10079
- https://docs.cpanel.net/cpanel/files/anonymous-ftp/
- https://www.ninjaone.com/it-hub/endpoint-security/what-is-ftp-anonymous-login/
- https://medium.com/nuculabs/setting-up-an-anonymous-ftp-server-775a258d1395
- https://stackoverflow.com/questions/3936911/how-can-i-login-anonymously-with-ftp-usr-bin-ftp
- https://www.cobalt.io/blog/anonymous-ftp-servers-overview
- https://forums.opto22.com/t/anonymous-ftp-login/366
---

# ftp-anonymous-login: FTP Anonymous Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xo1Vo4XfNompJTuq5MuOkTsYtcndH3LnRAS94EDCXSFVjXr5KjcBSdIo3Ma0ExHXsGqs5Opxcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ftp anonymous login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Anonymous FTP access allows anyone to access your public_ftp folder, allowing unidentified visitors to download (and possibly upload) files on your website. Anonymous FTP creates the potential for a security hole for hackers and is not recommended.

## PoC

```yaml
id: ftp-anonymous-login

info:
  name: FTP Anonymous Login
  author: C3l3si4n,pussycat0x
  severity: medium
  description: |
    Anonymous FTP access allows anyone to access your public_ftp folder, allowing unidentified visitors to download (and possibly upload) files on your website. Anonymous FTP creates the potential for a security hole for hackers and is not recommended.
  reference:
    - https://tools.ietf.org/html/rfc2577
  metadata:
    max-request: 1
    verified: true
  tags: network,ftp,default-login,tcp,vuln

tcp:
  - inputs:
      - data: "USER anonymous\r\n"
        read: 1024
      - data: "PASS anonymous\r\n"
        read: 1024

    host:
      - "{{Hostname}}"
    port: 21

    matchers-condition: and
    matchers:
      - type: word
        part: raw
        words:
          - "Anonymous access allowed,"
          - "Logged in anonymously"
          - "Anonymous user logged"
          - "Login successful"
          - "Guest login ok"
        condition: or

      - type: word
        part: raw
        words:
          - "HTTP/1.1"
          - "230."
          - ".230"
          - "User cannot log"
          - "ESMTP"
        negative: true
        condition: or
# digest: 490a00463044022077ce9df68603a5121a150b09d72f0289ed2ae784bfce57b0286c3dee3ee11bb902203c1d8625693a76b9650f6e3d5cb73785b9521cf0c5371fbd16284f15385f4461:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftp-anonymous-login-ftp-anonymous-login.yaml`](../../pocs/2025/2025_ftp-anonymous-login-ftp-anonymous-login.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/default-login/ftp-anonymous-login.yaml
- https://www.techtarget.com/whatis/definition/anonymous-FTP-File-Transfer-Protocol
- https://hackviser.com/tactics/pentesting/services/ftp
- https://learn.microsoft.com/en-us/iis/configuration/system.applicationhost/sites/site/ftpserver/security/authentication/anonymousauthentication
- https://www.tenable.com/plugins/nessus/10079
- https://docs.cpanel.net/cpanel/files/anonymous-ftp/
- https://www.ninjaone.com/it-hub/endpoint-security/what-is-ftp-anonymous-login/
- https://medium.com/nuculabs/setting-up-an-anonymous-ftp-server-775a258d1395
- https://stackoverflow.com/questions/3936911/how-can-i-login-anonymously-with-ftp-usr-bin-ftp
- https://www.cobalt.io/blog/anonymous-ftp-servers-overview
- https://forums.opto22.com/t/anonymous-ftp-login/366
