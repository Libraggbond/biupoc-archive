---
title: 用友GRP-U8Cloud /jmreport/loadTableData SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7pMN_y43aCdE89TLYG16MkFfTEZq8XOjv4lhMZ5hdYkD3RoimfoEo9MPvsm-pGztKw43hjxsSJp-F5SfRIlMJAlyViDn3bzKV42-i3YNiDRgGO4
references:
- https://stack.chaitin.com/vuldb/detail/3b1f61b6-8995-46cb-ae7f-16a693ec4bf4
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/%E7%94%A8%E5%8F%8BGRP-U8%E4%BB%BB%E6%84%8FSQL%E8%AF%AD%E5%8F%A5%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://github.com/zan8in/wy876-POC
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://github.com/mz21g/collect_POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC
- https://github.com/myh0st/scripts
---

# 用友GRP-U8Cloud /jmreport/loadTableData SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7pMN_y43aCdE89TLYG16MkFfTEZq8XOjv4lhMZ5hdYkD3RoimfoEo9MPvsm-pGztKw43hjxsSJp-F5SfRIlMJAlyViDn3bzKV42-i3YNiDRgGO4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8Cloud高校内控管理系统，是一套专为高校及高职高专设计的财务内控管理软件，旨在帮助学校实现财务业务的一体化、规范化与智能化管理。用友GRP-U8Cloud高校内控管理系统存在-前台SQL注入漏洞。攻击者可以利用此漏洞获取数据库信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3b1f61b6-8995-46cb-ae7f-16a693ec4bf4
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/%E7%94%A8%E5%8F%8BGRP-U8%E4%BB%BB%E6%84%8FSQL%E8%AF%AD%E5%8F%A5%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://github.com/zan8in/wy876-POC
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://github.com/mz21g/collect_POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC
- https://github.com/myh0st/scripts
