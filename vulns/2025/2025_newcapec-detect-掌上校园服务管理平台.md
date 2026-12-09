---
title: 'newcapec-detect: 掌上校园服务管理平台'
cve: ''
severity: 低危
type: ''
vendor: ''
product: 掌上校园服务管理平台
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/newcapec-detect.yaml
biupoc_url: https://poc.biu.life/ti/uB5NRpPxL6V4RZha5greXiCX7x1DRwKwzolL6cDY6hGyWHnfDFNUwqoXi32xZCv4keWWQvT8tjJyNK3Rr3CJhNTrbVQPBpKmrYk
references:
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://forum.butian.net/WZWSREL2luZGV4LnBocC9hcnRpY2xlLzI0Mg==
- https://wlaq.sdws.edu.cn/2024/0117/c2095a55140/pagem.htm
- https://www.newcapec.com/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/newcapec-rce.yaml
- https://www.newcapec.com.cn/
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
---

# newcapec-detect: 掌上校园服务管理平台

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uB5NRpPxL6V4RZha5greXiCX7x1DRwKwzolL6cDY6hGyWHnfDFNUwqoXi32xZCv4keWWQvT8tjJyNK3Rr3CJhNTrbVQPBpKmrYk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：掌上校园服务管理平台
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: icon_hash="-1278128358"

## PoC

```yaml
id: newcapec-detect

info:
  name: 掌上校园服务管理平台
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa: icon_hash="-1278128358"
  tags: newcapec,fingerprint
  created: 2023/07/12

rules:
  r0:
    request:
      method: GET
      path: /login.action
    expression: response.status == 200 && response.body.ibcontains(b'<title>掌上校园服务管理平台</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_newcapec-detect-掌上校园服务管理平台.yaml`](../../pocs/2025/2025_newcapec-detect-掌上校园服务管理平台.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/newcapec-detect.yaml
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://forum.butian.net/WZWSREL2luZGV4LnBocC9hcnRpY2xlLzI0Mg==
- https://wlaq.sdws.edu.cn/2024/0117/c2095a55140/pagem.htm
- https://www.newcapec.com/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/newcapec-rce.yaml
- https://www.newcapec.com.cn/
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
