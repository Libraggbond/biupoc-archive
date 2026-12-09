---
title: 关于用友U9Cloud存在文件包含漏洞的公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友U9
published: '2024-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nty_VzQnYC9bb7Rr9W73RcybFdb90Hp5XmLF7QYemviUooCxUP4H7KBjrrVuDsk591yqVPkWOLaVFrV20b1jV8viCt2sWCqjKypz8Hbg1Q
references:
- https://security.yonyou.com/#/noticeInfo?id=340
---

# 关于用友U9Cloud存在文件包含漏洞的公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nty_VzQnYC9bb7Rr9W73RcybFdb90Hp5XmLF7QYemviUooCxUP4H7KBjrrVuDsk591yqVPkWOLaVFrV20b1jV8viCt2sWCqjKypz8Hbg1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友U9
- **收录日期**：2024-10-14
- **PoC 状态**：Not yet public

## 描述

攻击者通过调用webservices接口（OnLine/UMWebService.asmx?op=GetLogContent） ，利用该接口可读取服务器端任意文件（如web.config）造成信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=340
