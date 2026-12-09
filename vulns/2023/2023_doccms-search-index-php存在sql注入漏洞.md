---
title: DocCMS search index.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: DocCms
published: '2023-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1CTURORIeyiGjpXE43Ab7SdxOP893P9FIRuoGfKwZAzUVlCsIJrtr6QmyRUd6GhAguET0hi67170O4q8Z74Lvfi5avAdUu8
references:
- https://www.ddpoc.com/DVB-2023-4914.html
---

# DocCMS search index.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1CTURORIeyiGjpXE43Ab7SdxOP893P9FIRuoGfKwZAzUVlCsIJrtr6QmyRUd6GhAguET0hi67170O4q8Z74Lvfi5avAdUu8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DocCms
- **收录日期**：2023-08-12
- **PoC 状态**：Not yet public

## 描述

DocCms采用网站功能模块化和网站风格模板化的设计方针，使得用户制作网站更加简易快捷，从而在企业网站建设领域应用非常广泛。该产品search文件keyword参数存在sql注入漏洞，可造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4914.html
