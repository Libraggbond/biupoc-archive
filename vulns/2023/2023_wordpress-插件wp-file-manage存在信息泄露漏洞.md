---
title: wordpress 插件wp-file-manage存在信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: wordpress
product: wp-file-manage
published: '2023-06-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XPcBsjM_drzsW_oUYBEnap1h0-6jQdy01tQZv7kPrnE1fsvGaztknVPyJ1M-376b0WwB7QN13BE4ArytDV3a-vBqbugZ2e59p5G4Y4mDb-1T
references:
- https://www.ddpoc.com/DVB-2023-4464.html
---

# wordpress 插件wp-file-manage存在信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XPcBsjM_drzsW_oUYBEnap1h0-6jQdy01tQZv7kPrnE1fsvGaztknVPyJ1M-376b0WwB7QN13BE4ArytDV3a-vBqbugZ2e59p5G4Y4mDb-1T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：wp-file-manage
- **收录日期**：2023-06-10
- **PoC 状态**：Not yet public

## 描述

File Manager 是一款WordPress文件管理器（以前叫WP File Manager），能在WordPress后台管理网站文件，实现在线上传、下载、压缩、解压缩、复制等功能，其存在数据库泄露漏洞，可获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4464.html
