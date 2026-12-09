---
title: PHPmyadmin-信息泄露phpinfo
cve: ''
severity: 低危
type: 信息泄漏
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o1o8fPk1XkqsjG9ZwmAP0pCiql7KILYVo-DGi2wzyfwqDQOF4DsORdCAkAkbPQTSN3TBa8r9cQ
references:
- https://www.ddpoc.com/DVB-2021-1350.html
---

# PHPmyadmin-信息泄露phpinfo

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o1o8fPk1XkqsjG9ZwmAP0pCiql7KILYVo-DGi2wzyfwqDQOF4DsORdCAkAkbPQTSN3TBa8r9cQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】PhpmytAdmin 【漏洞描述】由于管理员对Phpmyadmin页面配置不严导致phpinfo信息泄露，任何人都可以直接查看phpinfo内容，泄露服务器PHP配置信息以及网站跟目录，为黑客做下一步攻击铺垫

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1350.html
