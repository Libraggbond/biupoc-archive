---
title: 深信服上网优化管理系统 catjs.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 深信服
product: 深信服上网优化管理系统
published: '2023-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uscUsQSdoSnrHcmaTfEK4m7G3bkchc4SCDXlbjNgaF4aQAhLxa6qN3sMtoc108hOUn4PnkFjd2n1i0ZE8Dfq79ii2YJucG5Ch7IZifkjItAZ2KM5zRbhqBE
references:
- https://gobysec.net/updates#SANGFOR-IOMS
---

# 深信服上网优化管理系统 catjs.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uscUsQSdoSnrHcmaTfEK4m7G3bkchc4SCDXlbjNgaF4aQAhLxa6qN3sMtoc108hOUn4PnkFjd2n1i0ZE8Dfq79ii2YJucG5Ch7IZifkjItAZ2KM5zRbhqBE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：深信服上网优化管理系统
- **收录日期**：2023-07-20
- **PoC 状态**：Not yet public

## 描述

深信服上网优化管理系统无需调整网络部署,支持以网桥模式透明串接在组织网络中;同时内网用户无视任何变动,保持原有上网习惯即可直接上网、立即加速，使所有的数据中心、链路和服务器都得到充分利用。其中 catjs.php 文件存在任意文件读取漏洞，攻击者通过漏洞可以下载服务器中的任意文件，泄漏服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#SANGFOR-IOMS
