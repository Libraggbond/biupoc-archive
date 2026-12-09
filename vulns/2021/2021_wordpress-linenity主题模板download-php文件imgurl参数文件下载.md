---
title: wordpress linenity主题模板download.php文件imgurl参数文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yWIy6MJ2smD476Mh6tzvFj8BDWx2lmOGNDVH9-u5slbGvY8ATDRCE0J4t1qU-mAI6SrYkEPKbMMpDhR9nGsmfGHzDOPqV0mtAhdcFqKIrFcQT7xCmfW7V2gud29t0QY
references:
- https://www.ddpoc.com/DVB-2021-1698.html
---

# wordpress linenity主题模板download.php文件imgurl参数文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yWIy6MJ2smD476Mh6tzvFj8BDWx2lmOGNDVH9-u5slbGvY8ATDRCE0J4t1qU-mAI6SrYkEPKbMMpDhR9nGsmfGHzDOPqV0mtAhdcFqKIrFcQT7xCmfW7V2gud29t0QY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress的linenity主题模板 【漏洞描述】wordpress的linenity主题模板/wp-content/themes/linenity/functions/download.php文件imgurl参数存在目录遍历导致文件下载漏洞，可下载数据库配置文件，系统配置等敏感文件，导致攻击者顺利进入数据库或者系统的敏感信息，甚至可能导致网站或者服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1698.html
