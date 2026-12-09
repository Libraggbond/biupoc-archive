---
title: 亿玛智慧能源管理平台removeWxCust存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿玛智慧能源管理平台removeWxCust
published: '2026-03-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1NU-A2NYnOzniHKxp9LQGsfmW_Y6cOl2uQmsuDIRg-Le9ILxoitlQ52Iytgma_tHLEeIUAVtzA6K6dbDzAT5_n73oxN5W13Hs0qe2JsGV3yYPuLe4KuCgsrE
references:
- https://www.ddpoc.com/DVB-2026-11022.html
- https://www.momosec.cn/vulnerability
- https://avd.aliyun.com/detail?id=AVD-2025-1781622
---

# 亿玛智慧能源管理平台removeWxCust存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1NU-A2NYnOzniHKxp9LQGsfmW_Y6cOl2uQmsuDIRg-Le9ILxoitlQ52Iytgma_tHLEeIUAVtzA6K6dbDzAT5_n73oxN5W13Hs0qe2JsGV3yYPuLe4KuCgsrE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿玛智慧能源管理平台removeWxCust
- **收录日期**：2026-03-25
- **PoC 状态**：Not yet public

## 描述

亿玛智慧能源管理平台中的 `removeWxCust`接口存在SQL注入漏洞，该漏洞使得攻击者能够通过构造特定的输入参数，直接影响数据库查询语句的执行。这种安全隐患可能导致 unauthorized数据访问、数据泄露或篡改，严重影响系统的安全性和数据完整性。为防止此类攻击，建议对用户输入进行严格的参数化处理和验证，确保数据库操作的安全性，从而有效降低SQL注入风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11022.html
- https://www.momosec.cn/vulnerability
- https://avd.aliyun.com/detail?id=AVD-2025-1781622
