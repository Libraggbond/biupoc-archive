---
title: 'ftpconfig: Atom remote-ssh ftpconfig Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Atom remote-ssh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ftpconfig.yaml
biupoc_url: https://poc.biu.life/ti/PQbi5eg3Kc-j1rUlzLQdvi15kM_5S8sCPrwjA8FWHkfLDsWFsArxZXyIx9ClW10mlFAGkVFhFvyWpGNubEqR
references:
- https://github.com/Yohann76/DorkingTools
- https://github.com/techgaun/github-dorks
- https://www.scribd.com/document/696455514/Github-Dorks
- https://www.scribd.com/document/750003702/nykaa
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://vulners.com/openvas/OPENVAS:1361412562310108346
- https://gist.github.com/grantat/b902d3da437e4226b313230d53828179
- https://github.com/icetee/remote-ftp
- https://leangaurav.medium.com/remote-development-with-atom-3cc68e9f0fc4
---

# ftpconfig: Atom remote-ssh ftpconfig Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PQbi5eg3Kc-j1rUlzLQdvi15kM_5S8sCPrwjA8FWHkfLDsWFsArxZXyIx9ClW10mlFAGkVFhFvyWpGNubEqR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Atom remote-ssh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Created by remote-ssh for Atom, contains SFTP/SSH server details and credentials

## PoC

```yaml
id: ftpconfig

info:
  name: Atom remote-ssh ftpconfig Exposure
  author: geeknik,DhiyaneshDK
  severity: high
  description: Created by remote-ssh for Atom, contains SFTP/SSH server details and credentials
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:ftpconfig
  tags: atom,ftp,config,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.ftpconfig"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"protocol":'
          - '"host":'
          - '"user":'
          - '"passphrase":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204f30cccbc75740e1aed43554350a5e4bcb63d86d1bd56a6429f5da0342f78992022100e630481645e40a51e2ec7c051e6f758f6641a8b3604a9c0c6f2660b8b33e77a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftpconfig-atom-remote-ssh-ftpconfig-exposure.yaml`](../../pocs/2025/2025_ftpconfig-atom-remote-ssh-ftpconfig-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ftpconfig.yaml
- https://github.com/Yohann76/DorkingTools
- https://github.com/techgaun/github-dorks
- https://www.scribd.com/document/696455514/Github-Dorks
- https://www.scribd.com/document/750003702/nykaa
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://vulners.com/openvas/OPENVAS:1361412562310108346
- https://gist.github.com/grantat/b902d3da437e4226b313230d53828179
- https://github.com/icetee/remote-ftp
- https://leangaurav.medium.com/remote-development-with-atom-3cc68e9f0fc4
