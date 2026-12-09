---
title: 杭州九麒科技BigAnt-Admin down存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: BigAnt
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5gnxa4ewRA6QxOhrllNznJMXOqixRM75L-7RTkPCmvuYYDZR1L9zBk0kIPxDRnUBk0QUbNqHp966dC4yJgNww99ot_baBZ37yI4PFcYBxv4YszTCs6K2g2YPYJQ
references:
- https://cn-sec.com/archives/4310886.html
- https://cn-sec.com/archives/tag/bigant
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/main/README_202505.md
---

# 杭州九麒科技BigAnt-Admin down存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5gnxa4ewRA6QxOhrllNznJMXOqixRM75L-7RTkPCmvuYYDZR1L9zBk0kIPxDRnUBk0QUbNqHp966dC4yJgNww99ot_baBZ37yI4PFcYBxv4YszTCs6K2g2YPYJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：BigAnt
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技旗下的BigAnt-Admin系统被曝存在高危安全漏洞，攻击者可利用未授权的任意文件读取漏洞（路径遍历）获取服务器敏感文件（如配置文件、数据库凭证、系统日志等），可能导致数据泄露或系统权限沦陷。漏洞成因涉及对用户输入路径参数未做规范化校验，建议通过升级补丁或严格过滤`../`等特殊字符进行防护。目前厂商已发布修复版本，建议企业用户立即进行安全更新。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4310886.html
- https://cn-sec.com/archives/tag/bigant
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/main/README_202505.md
