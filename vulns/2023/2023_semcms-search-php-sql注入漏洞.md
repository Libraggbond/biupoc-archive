---
title: SEMCMS search.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: mingsoft
product: MCMS
published: '2023-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0aZAaeMGBjT1gHnTnkaP7sZ02cLvJTR_nm_b1DyRq6zyhCLuBbY91d_GcT3uR1IgBTqy_tSLrhkRCA
references:
- https://www.ddpoc.com/DVB-2023-5175.html
---

# SEMCMS search.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0aZAaeMGBjT1gHnTnkaP7sZ02cLvJTR_nm_b1DyRq6zyhCLuBbY91d_GcT3uR1IgBTqy_tSLrhkRCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：MCMS
- **收录日期**：2023-09-26
- **PoC 状态**：Not yet public

## 描述

SEMCMS是一套开源外贸企业网站管理系统，主要用于外贸企业，兼容IE、Firefox等主流浏览器。SEMCMS search.php文件存在 SQL注入漏洞，攻击者可通过SQL注入可获取敏感信息甚至获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5175.html
