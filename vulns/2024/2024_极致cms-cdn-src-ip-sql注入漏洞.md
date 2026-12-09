---
title: 极致CMS Cdn-Src-Ip SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 极致CMS
published: '2024-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iSu5Y5YnEs5ZRlHvEEHJ1H96sko3UdtSwDeVtfurroHF8aRHuR4PrDp9NMsXhLYcPLbm_b8ctlouXRYuuA
references:
- https://www.ddpoc.com/DVB-2024-6268.html
---

# 极致CMS Cdn-Src-Ip SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iSu5Y5YnEs5ZRlHvEEHJ1H96sko3UdtSwDeVtfurroHF8aRHuR4PrDp9NMsXhLYcPLbm_b8ctlouXRYuuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：极致CMS
- **收录日期**：2024-02-27
- **PoC 状态**：Not yet public

## 描述

极致CMS是中国极致网络科技公司的一套开源的内容管理系统（CMS）。极致CMS1.6.7 版本存在安全漏洞，该漏洞源于FrPHP\\common\\Functions.php 的CDN-SRC-IP 参数存在SQL注入漏洞，攻击者可获取密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6268.html
