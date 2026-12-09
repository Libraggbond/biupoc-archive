---
title: 'azuredeploy-json: Azure Resource Manager Template - File Exposure'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azuredeploy-json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/azuredeploy-json.yaml
biupoc_url: https://poc.biu.life/ti/mXtweZ7_DpynYCsHKImO8MXvuc1QpgBgv5exSLfeAp-mMXJFMyJKrFw7X7BDrCSNht6FfWMZngc-wHfVz8PX-P2x0ozauSWto5T99r2PjO2-X-ZX5Mo
references:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/overview
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/linked-templates
- https://medium.com/@devaaravindlutukurty/azure-active-directory-vulnerability-how-credential-leaks-expose-your-cloud-5d022898fc5b
- https://www.darkreading.com/cybersecurity-operations/public-file-leaks-azure-activedirectory-credentials
- https://www.scworld.com/brief/azure-ad-credentials-exposed-by-unsecured-json-config-file
- https://purple-ops.io/blog/azure-ad-json-leak
- https://www.infosecurity-magazine.com/news/azure-ad-credentials-exposed/
- https://petri.com/azure-ad-credentials-leak-json-cloud-attack/
- https://github.com/Azure/azure-quickstart-templates
- https://learn.microsoft.com/en-us/answers/questions/2275567/how-do-i-get-azuredeploy-json-and-azuredeploy-para
---

# azuredeploy-json: Azure Resource Manager Template - File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mXtweZ7_DpynYCsHKImO8MXvuc1QpgBgv5exSLfeAp-mMXJFMyJKrFw7X7BDrCSNht6FfWMZngc-wHfVz8PX-P2x0ozauSWto5T99r2PjO2-X-ZX5Mo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azuredeploy-json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Azure Resource Manager deploy file is disclosed.

## PoC

```yaml
id: azuredeploy-json

info:
  name: Azure Resource Manager Template - File Exposure
  author: DhiyaneshDk
  severity: medium
  description: Azure Resource Manager deploy file is disclosed.
  reference:
    - https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/parameter-files
    - https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/template-tutorial-use-template-reference?tabs=CLI
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="azuredeploy.json"
  tags: azure,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/azuredeploy.json"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"$schema":'
          - '"contentVersion":'
          - '"parameters":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210089b231c195f8a16ac9c0f52087a3f24c7e3aa78c9f624cbb2f8b6380f261dde40220458db4f188f535319c2e745f3511d551005ddd8cf5b617b836fbf35009f396c9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azuredeploy-json-azure-resource-manager-template-file-exposure.yaml`](../../pocs/2025/2025_azuredeploy-json-azure-resource-manager-template-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/azuredeploy-json.yaml
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/overview
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/linked-templates
- https://medium.com/@devaaravindlutukurty/azure-active-directory-vulnerability-how-credential-leaks-expose-your-cloud-5d022898fc5b
- https://www.darkreading.com/cybersecurity-operations/public-file-leaks-azure-activedirectory-credentials
- https://www.scworld.com/brief/azure-ad-credentials-exposed-by-unsecured-json-config-file
- https://purple-ops.io/blog/azure-ad-json-leak
- https://www.infosecurity-magazine.com/news/azure-ad-credentials-exposed/
- https://petri.com/azure-ad-credentials-leak-json-cloud-attack/
- https://github.com/Azure/azure-quickstart-templates
- https://learn.microsoft.com/en-us/answers/questions/2275567/how-do-i-get-azuredeploy-json-and-azuredeploy-para
