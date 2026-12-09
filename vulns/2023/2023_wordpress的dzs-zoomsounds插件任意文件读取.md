---
title: wordpress的DZS Zoomsounds插件任意文件读取
cve: ''
severity: 高危
type: 任意文件下载
vendor: wordpress
product: WordPress
published: '2023-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eBckHxfz_X7ZBGRTx9xalNNnbidr2CL6zSIEzPkG5HDXvc82pYZdov6jAlDcXOHr6Z3g-ZdVOd3rkiRB6IPBVWnIimKcS2E_xHWd
references:
- https://www.ddpoc.com/DVB-2023-4759.html
---

# wordpress的DZS Zoomsounds插件任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eBckHxfz_X7ZBGRTx9xalNNnbidr2CL6zSIEzPkG5HDXvc82pYZdov6jAlDcXOHr6Z3g-ZdVOd3rkiRB6IPBVWnIimKcS2E_xHWd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：WordPress
- **收录日期**：2023-07-14
- **PoC 状态**：Not yet public

## 描述

该插件允许使用链接参数中的目录遍历通过dzsap_download操作下载任意文件，包括wp-config.php，/etc/passwd等敏感配置文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4759.html
