---
title: 索贝融媒体 search 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2024-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YJiyswXdQsoW3mZdZgHLt862CpoSd2RXGYndDmmSEFPdypTAJrvvg3TjtuU0ZOIcm2oIGDaam3QSp9vZrPhcE_au1lvRCsk
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8478.html
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://cn-sec.com/archives/3425082.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 索贝融媒体 search 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YJiyswXdQsoW3mZdZgHLt862CpoSd2RXGYndDmmSEFPdypTAJrvvg3TjtuU0ZOIcm2oIGDaam3QSp9vZrPhcE_au1lvRCsk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2024-11-19
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过将恶意SQL代码插入到应用程序的输入字段，从而篡改原本的SQL查询。通过这种方式，攻击者可能获取未授权的数据库访问权限，执行敏感数据查询、修改数据，甚至删除数据库内容。其成因主要是开发者未对用户输入进行充分的校验和过滤，导致用户输入被直接嵌入SQL语句中执行。常见的防御措施包括使用参数化查询（PreparedStatements）或存储过程，避免直接拼接用户输入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8478.html
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://cn-sec.com/archives/3425082.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
