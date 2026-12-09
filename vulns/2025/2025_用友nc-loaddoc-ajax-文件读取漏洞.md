---
title: 用友NC loadDoc.ajax 文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 用友
product: 用友NC
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zuf-vrJkYZ7teaNbQLJiJczkNqMPvNYl0SWWxRxyRol7OeZlnl3hF0cQevWLOVqF5j5z5ovCEw748Y7Fz3_3XdmsHA
references:
- https://mrxn.net/jswz/yonyou-nc-uapws-loadDoc-fileread.html
- https://7dian.us/cves/a9305918.html
- https://cn-sec.com/archives/4159343.html
- https://www.tutusec.com/1985.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友NC loadDoc.ajax 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zuf-vrJkYZ7teaNbQLJiJczkNqMPvNYl0SWWxRxyRol7OeZlnl3hF0cQevWLOVqF5j5z5ovCEw748Y7Fz3_3XdmsHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：用友NC
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

用友 NC是一种商业级的企业资源规划，为企业提供全面的管理解决方案，包括财务管理、采购管理、销售管理、人力资源管理等功能，基于云原生架构，深度应用新一代数字技术，打造开放、互联、融合、智能的一体化云平台，支持公有云、混合云、专属云的灵活部署模式。聚焦数字化管理、数字化经营、数字化平台等三大企业数字化转型战略方向，提供涵盖数字营销、智能制造、财务共享、人力共享与协同，智慧采购、数字中台等18大解决方案，助力大型企业全面落地数字化和业务流程优化。用友NCloadDoc 接口处 ws 参数存在文件读取漏洞，攻击者可以利用该漏洞读取设备上任意文件内容，造成敏感信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-uapws-loadDoc-fileread.html
- https://7dian.us/cves/a9305918.html
- https://cn-sec.com/archives/4159343.html
- https://www.tutusec.com/1985.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
