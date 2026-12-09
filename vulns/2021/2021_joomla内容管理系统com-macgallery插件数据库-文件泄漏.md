---
title: Joomla内容管理系统com_macgallery插件数据库-文件泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: joomla
product: Joomla
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T0dyp0a26K4YDCdn61feRwo1m1XhHTj1SOtAsr2BVjzy3sJvinq8-3Ywhv7rYktfQwin1Mqh6kfFFsWvxvma7X_xFexn6ecDlh_pmx-4dNm-Z2Cz4U1a6mC6HWkS
references:
- https://www.ddpoc.com/DVB-2021-334.html
---

# Joomla内容管理系统com_macgallery插件数据库-文件泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T0dyp0a26K4YDCdn61feRwo1m1XhHTj1SOtAsr2BVjzy3sJvinq8-3Ywhv7rYktfQwin1Mqh6kfFFsWvxvma7X_xFexn6ecDlh_pmx-4dNm-Z2Cz4U1a6mC6HWkS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Joomla
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Joomla 【漏洞描述】Joomla!是一套全球知名的内容管理系统。Joomla!是使用PHP语言加上MySQL数据库所开发的软件系统，目前最新版本是3.8。Joomla上的插件com_macgallery存在数据库文件泄露，攻击者只要访问网站路径下的/install.sql就可以看出安装时执行的sql语句，泄露的网站敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-334.html
