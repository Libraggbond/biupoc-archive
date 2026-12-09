---
title: 'node-ecstatic-listing: Node ecstatic Directory Listing'
cve: ''
severity: 低危
type: ''
vendor: ecstatic_project
product: node-ecstatic-listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/ecstatic/node-ecstatic-listing.yaml
biupoc_url: https://poc.biu.life/ti/wfyyd05iD2-WgkABu6eubVVBJiRZxMqsoKFyl4VhqCaloU8LT31MwV9BNOqWMuongQ0NjARNpYN2c4QbWVbN_CTV
references:
- https://github.com/jfhbrook/node-ecstatic
- https://tripla.dk/2020/03/26/multiple-vulnerabilities-in-nodejs-ecstatic-http-server-http-party/
- https://s4e.io/tools/node-ecstatic-directory-listing-vulnerability-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/ecstatic/node-ecstatic-listing.yaml
- https://github.com/jfhbrook/node-ecstatic/issues/259
- https://stackoverflow.com/questions/7806543/browsing-static-file-directory-tree-in-node-js-express
---

# node-ecstatic-listing: Node ecstatic Directory Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wfyyd05iD2-WgkABu6eubVVBJiRZxMqsoKFyl4VhqCaloU8LT31MwV9BNOqWMuongQ0NjARNpYN2c4QbWVbN_CTV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：node-ecstatic-listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Directiory listing enabled in Node ecstatic.

## PoC

```yaml
id: node-ecstatic-listing

info:
  name: Node ecstatic Directory Listing
  author: DhiyaneshDK
  severity: low
  description: Directiory listing enabled in Node ecstatic.
  reference:
    - https://tripla.dk/2020/03/26/multiple-vulnerabilities-in-nodejs-ecstatic-http-server-http-party/
  classification:
    cpe: cpe:2.3:a:ecstatic_project:ecstatic:*:*:*:*:node.js:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: 'server: "ecstatic"'
    product: ecstatic
    vendor: ecstatic_project
  tags: node,js,listing,ecstatic,vuln


http:
  - method: GET
    path:
      - "{{BaseURL}}/img/"
    headers:
      Range: 10000

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Index of /img/</title>"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f7758cd7bc1d7839b40453075ffde10a9e42457160e0459f84f770c1e56e40be0220606649db6c238f8c6fb733ab8eea3aad96c79c6d4a09423e72a0ec77907ce479:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_node-ecstatic-listing-node-ecstatic-directory-listing.yaml`](../../pocs/2025/2025_node-ecstatic-listing-node-ecstatic-directory-listing.yaml)


## 参考链接

- https://github.com/jfhbrook/node-ecstatic
- https://tripla.dk/2020/03/26/multiple-vulnerabilities-in-nodejs-ecstatic-http-server-http-party/
- https://s4e.io/tools/node-ecstatic-directory-listing-vulnerability-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/ecstatic/node-ecstatic-listing.yaml
- https://github.com/jfhbrook/node-ecstatic/issues/259
- https://stackoverflow.com/questions/7806543/browsing-static-file-directory-tree-in-node-js-express
