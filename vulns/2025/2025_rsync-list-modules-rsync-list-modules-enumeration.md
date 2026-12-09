---
title: 'rsync-list-modules: Rsync List Modules - Enumeration'
cve: ''
severity: 低危
type: ''
vendor: ''
product: rsync
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/rsync/rsync-list-modules.yaml
biupoc_url: https://poc.biu.life/ti/mJGpcSHIBTQGTi3mFAI9GPXwKmDUuHaSBsjoMuze7JH3YELmWWHzrl-485fyHBpvUlqyNMwEzcaNWhD_xJUdFdy6BBU
references:
- https://nmap.org/nsedoc/scripts/rsync-list-modules.html
- https://hackviser.com/tactics/pentesting/services/rsync
- https://www.rapid7.com/db/modules/auxiliary/scanner/rsync/modules_list/
- https://github.com/nmap/nmap/blob/master/scripts/rsync-list-modules.nse
- https://hacktricks.wiki/en/network-services-pentesting/873-pentesting-rsync.html
- https://www.verylazytech.com/network-pentesting/rsync-port-873
- https://medium.com/r3d-buck3t/attack-insecure-rsync-service-928951af34ed
- https://www.netspi.com/blog/technical-blog/network-pentesting/linux-hacking-case-studies-part-1-rsync/
---

# rsync-list-modules: Rsync List Modules - Enumeration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mJGpcSHIBTQGTi3mFAI9GPXwKmDUuHaSBsjoMuze7JH3YELmWWHzrl-485fyHBpvUlqyNMwEzcaNWhD_xJUdFdy6BBU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：rsync
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Lists modules available for rsync (remote file sync) synchronization.

## PoC

```yaml
id: rsync-list-modules

info:
  name: Rsync List Modules - Enumeration
  author: pussycat0x
  severity: low
  description: |
    Lists modules available for rsync (remote file sync) synchronization.
  reference:
    - https://nmap.org/nsedoc/scripts/rsync-list-modules.html
  metadata:
    verified: true
    max-request: 1
    shodan-query: port:873
  tags: network,rsync,enum,js,discovery

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      let m = require('nuclei/rsync');
      let response = m.IsRsync(Host,Port);
      if (response && response.IsRsync === true) {
        const bannerVersion = response.Banner;
        const c = require("nuclei/net");
        const data = "@RSYNCD: 31.0\n\n"
        const conn = c.Open('tcp', `${Host}:${Port}`);
        conn.Send(data);
        response = conn.RecvFullString(1024)
        const rsyncRegex = /@RSYNCD: EXIT|@RSYNCD: 31.0|@RSYNCD:|@RSYNCD: 30.0/g;
        const resultString = response.replace(rsyncRegex, "");
        const whitespaceRegex = /[\s\t\n]+/g;
        const finalResult = resultString.replace(whitespaceRegex, "  ");
        let cleanResult = finalResult;
        if (Array.isArray(cleanResult)) {
          cleanResult = cleanResult[0];
        }
        cleanResult = cleanResult
          .replace(new RegExp(`^${bannerVersion}\\s+`, 'g'), '')
          .replace(/^\d+\.\d+\s+/, '')
          .replace(/^\d+\s+/, '')
          .trim();
        if (cleanResult === "") {
          exit();
        }
        else {
          response = cleanResult;
        }
      } else {
        exit();
      }
      response

    args:
      Host: "{{Host}}"
      Port: 873

    matchers:
      - type: word
        negative: true
        words:
          - "HTTP/1.1"

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022022dbd6c3e7ccb4608941534933675f51e25abcf6779b1edd06e367e1b6e7ea3a02210089d2ad9f18d1180dbc88ede475a5671224a4b8c0a64fa803b1bdc965f489c7fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rsync-list-modules-rsync-list-modules-enumeration.yaml`](../../pocs/2025/2025_rsync-list-modules-rsync-list-modules-enumeration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/enumeration/rsync/rsync-list-modules.yaml
- https://nmap.org/nsedoc/scripts/rsync-list-modules.html
- https://hackviser.com/tactics/pentesting/services/rsync
- https://www.rapid7.com/db/modules/auxiliary/scanner/rsync/modules_list/
- https://github.com/nmap/nmap/blob/master/scripts/rsync-list-modules.nse
- https://hacktricks.wiki/en/network-services-pentesting/873-pentesting-rsync.html
- https://www.verylazytech.com/network-pentesting/rsync-port-873
- https://medium.com/r3d-buck3t/attack-insecure-rsync-service-928951af34ed
- https://www.netspi.com/blog/technical-blog/network-pentesting/linux-hacking-case-studies-part-1-rsync/
