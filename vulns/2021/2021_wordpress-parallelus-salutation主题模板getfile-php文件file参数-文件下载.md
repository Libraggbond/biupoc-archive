---
title: Wordpress parallelus-salutation主题模板getfile.php文件file参数-文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9WqfETbvoh9lxQTdKu2t-5f1NFN-pbpovlf8MWRNxDyD8hMMGdzBqkz4pfbCPIJss_OPItES7WEUM1vq5Nwt_ufvpdmOmnnkpFIgA2IDie8vvOkV_Ut5vrJ0iqdKxH21ybxqYOmCQ6Y
references:
- https://www.ddpoc.com/DVB-2021-1700.html
---

# Wordpress parallelus-salutation主题模板getfile.php文件file参数-文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9WqfETbvoh9lxQTdKu2t-5f1NFN-pbpovlf8MWRNxDyD8hMMGdzBqkz4pfbCPIJss_OPItES7WEUM1vq5Nwt_ufvpdmOmnnkpFIgA2IDie8vvOkV_Ut5vrJ0iqdKxH21ybxqYOmCQ6Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Wordpress的miniaudioplayer音乐插件 【漏洞描述】Wordpress的miniaudioplayer音乐插件/wp-content/themes/parallelus-salutation/framework/utilities/download/getfile.php文件file参数存在文件下载漏洞，可下载系统配置文件，导致攻击者顺利进入数据库或者系统的敏感信息，甚至网站或者服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1700.html
