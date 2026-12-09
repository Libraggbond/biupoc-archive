---
title: Typecho 远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: typecho
product: Typecho
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ROsSQRibZOpILDaNlGu9_z_OAAmYN_zY5ZeuC5oAklo58yvjS1bBjv03sybiLKeuRT5qF31mmf_N4LQ
references:
- https://www.wangsansan.com/archives/18/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/typeecho/typecho%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/wuhongbin/p/15526142.html
- https://avd.aliyun.com/detail?id=AVD-2023-24114
- https://blog.nsfocus.net/typecho-vulnerability-analysis/
- https://lorexxar.cn/2017/10/26/typecho-getshell/
- https://github.com/typecho/typecho/issues/1523
- https://www.tenable.com/cve/CVE-2023-24114
- https://medium.com/@knownsec404team/analysis-of-typecho-front-end-getshell-vulnerability-4c1ce43eaeaa
- https://www.cnblogs.com/zhaijiahui/p/7763804.html
---

# Typecho 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ROsSQRibZOpILDaNlGu9_z_OAAmYN_zY5ZeuC5oAklo58yvjS1bBjv03sybiLKeuRT5qF31mmf_N4LQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：Typecho
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

Typecho 是一款博客程序，它在 GPL version 2 许可证下发行，基于 PHP (需要 PHP5 以上版本)构建,可以运行在各种平台上，支持多种数据库(Mysql, PostgreSQL, SQLite)，在国内使用较广。在2017年10月24日之前的版本存在一处疑似后门的反序列化漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wangsansan.com/archives/18/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/typeecho/typecho%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/wuhongbin/p/15526142.html
- https://avd.aliyun.com/detail?id=AVD-2023-24114
- https://blog.nsfocus.net/typecho-vulnerability-analysis/
- https://lorexxar.cn/2017/10/26/typecho-getshell/
- https://github.com/typecho/typecho/issues/1523
- https://www.tenable.com/cve/CVE-2023-24114
- https://medium.com/@knownsec404team/analysis-of-typecho-front-end-getshell-vulnerability-4c1ce43eaeaa
- https://www.cnblogs.com/zhaijiahui/p/7763804.html
