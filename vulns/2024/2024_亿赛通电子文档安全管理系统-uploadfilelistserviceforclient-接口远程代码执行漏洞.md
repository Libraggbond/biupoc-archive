---
title: 亿赛通电子文档安全管理系统 UploadFileListServiceForClient 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-02-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8rgKLP-5ma9QvnF1VZZV2nfc-IY6Ht7Js274K3z4p3U0wtkXsPbN-2Drry8Qu1PPW06A4cxkPqYwvXdeEFKm6vZT5r7-Vr2iB8CtPJFvFdIGyT0Acfum8a3fYfepJSJT7Dh1jIl811MI-7NG1dIsbBgCy0pceOHFwzbiXfUID80
references:
- https://gobysec.net/updates#Esafenet
---

# 亿赛通电子文档安全管理系统 UploadFileListServiceForClient 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8rgKLP-5ma9QvnF1VZZV2nfc-IY6Ht7Js274K3z4p3U0wtkXsPbN-2Drry8Qu1PPW06A4cxkPqYwvXdeEFKm6vZT5r7-Vr2iB8CtPJFvFdIGyT0Acfum8a3fYfepJSJT7Dh1jIl811MI-7NG1dIsbBgCy0pceOHFwzbiXfUID80) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-02-04
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统（简称：CDG）是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，系统具有透明加密、主动加密、智能加密等多种加密方式，用户可根据部门涉密程度的不同（如核心部门和普通部门），部署力度轻重不一的梯度式文档加密防护，实现技术、管理、审计进行有机的结合，在内部构建起立体化的整体信息防泄露体系，使得成本、效率和安全三者达到平衡，实现电子文档的数据安全。亿赛通电子文档安全管理系统存在代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Esafenet
