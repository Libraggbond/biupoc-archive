---
title: 用友NC及NC Cloud系统 /uapws/service/nc.itf.bap.service.IBapIOService getBapTableDatas SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VFz5zO4yndXrqrde5BS13b9qIpdN4GuncqA4YA2BBs2AP81-X1HMZfbd02E1Uj8egDZ3D5s4p25MF8ZoXtHutF_lJAcpMhqamwMARPG4W-tC6ge6oIPIGmO7hKdSSo0kPGYRE2jTEhNxipZJd8jTmfldS1WhNfATSktu
references:
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://cn-sec.com/archives/4221978.html
- https://github.com/kk12-30/2025hvv
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
---

# 用友NC及NC Cloud系统 /uapws/service/nc.itf.bap.service.IBapIOService getBapTableDatas SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VFz5zO4yndXrqrde5BS13b9qIpdN4GuncqA4YA2BBs2AP81-X1HMZfbd02E1Uj8egDZ3D5s4p25MF8ZoXtHutF_lJAcpMhqamwMARPG4W-tC6ge6oIPIGmO7hKdSSo0kPGYRE2jTEhNxipZJd8jTmfldS1WhNfATSktu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

用友 NC 及 NC Cloud 系统的 IBapIOService 接口在处理 getBapTableDatas 请求时，未对输入数据做安全校验，攻击者可构造恶意 XML 请求注入 SQL 语句，非法获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://cn-sec.com/archives/4221978.html
- https://github.com/kk12-30/2025hvv
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
