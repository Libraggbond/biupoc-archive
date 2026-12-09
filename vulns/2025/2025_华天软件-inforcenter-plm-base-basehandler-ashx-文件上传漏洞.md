---
title: 华天软件 InforCenter PLM /Base/BaseHandler.ashx 文件上传漏洞
cve: ''
severity: 严重
type: HW-2023,文件上传
vendor: ''
product: 华天软件InforCenter PLM
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j5wRzlvujtC2L7AzjqOIkSjm07tSnxAdn6iBg2Zb0S_-u4qv8htzazt_96HNezY7VvDmHevv-VbVnrA0WxAqBbl68friJOriH7zP5evbMOheDeeCzJSYM5Dd5rA-
references:
- https://blog.csdn.net/m0_54342116/article/details/152610043
- https://blog.csdn.net/r2s3t4/article/details/155040719
- https://www.ddpoc.com/DVB-2024-5866.html
- https://www.ddpoc.com/DVB-2024-8104.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2023-5047.html
---

# 华天软件 InforCenter PLM /Base/BaseHandler.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j5wRzlvujtC2L7AzjqOIkSjm07tSnxAdn6iBg2Zb0S_-u4qv8htzazt_96HNezY7VvDmHevv-VbVnrA0WxAqBbl68friJOriH7zP5evbMOheDeeCzJSYM5Dd5rA-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2023,文件上传
- **影响产品**：华天软件InforCenter PLM
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

华天软件InforCenter PLM，覆盖项目管理、产品数据管理、工艺设计与管理、车间无纸化四个层次,为企业搭建高效研发的数智平台。华天软件PLM规范企业的产品研发过程，加快研发进度，保证企业研发数据的准确性和统一性，为工艺、生产、财务、采购等业务提供统一的数据源头。漏洞危害：攻击者通过某个接口任意上传文件，导致获取服务器webshell权限，同时可远程进行恶意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/m0_54342116/article/details/152610043
- https://blog.csdn.net/r2s3t4/article/details/155040719
- https://www.ddpoc.com/DVB-2024-5866.html
- https://www.ddpoc.com/DVB-2024-8104.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2023-5047.html
