---
title: eking管理易 /Html5Upload.ihtm 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: eking管理易
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ER6xR-2S250_WtcShWl-9ZGjUg_gKgVmoQ2sFjmCIeUd8BtKUcSy26dD3r3OOxb9CpbkBL7jt1RFYdZS3exTVC51MbY8G4TCb6es7u1S
references: []
---

# eking管理易 /Html5Upload.ihtm 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ER6xR-2S250_WtcShWl-9ZGjUg_gKgVmoQ2sFjmCIeUd8BtKUcSy26dD3r3OOxb9CpbkBL7jt1RFYdZS3exTVC51MbY8G4TCb6es7u1S) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：eking管理易
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

EKing管理易是一款专为广告制品制作企业量身定制的管理软件产品，由广州易凯软件技术有限公司开发,管理易基于久经考验的JAVA企业版技术研发，汇聚了数百家行业用户的管理精髓，旨在帮助广告装饰、有机工艺、展览展示、有机丝印、喷绘写真等广告标识制作企业实现规范化、科学化管理，提升运营效率，降低运营成本。eking管理易Html5Upload接口存在任意文件上传漏洞，未经身份验证的远程攻击者可利用此漏洞上传任意文件，在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
