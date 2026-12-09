---
title: 亿赛通电子文档安全管理系统 /CDGServer3/document/UploadFileManagerService 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jPwKv1yEhq3xWF5AYHvBuafavTl9UTEQKEvOw-tPyi-B4J2vHjsgKA1w_ULvRRIniM_6tYd2VV5aDtO_rsbrrph7QjWE5qb7Su9gpZbhOkedb4n6jCxSXN4Uj3rTI6ZDVnEcij-xX2fEsT5MOVF6p5dBTGVembYTd3nAyg7qqmslVIo
references:
- https://gobysec.net/updates#ESAFENET
---

# 亿赛通电子文档安全管理系统 /CDGServer3/document/UploadFileManagerService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jPwKv1yEhq3xWF5AYHvBuafavTl9UTEQKEvOw-tPyi-B4J2vHjsgKA1w_ULvRRIniM_6tYd2VV5aDtO_rsbrrph7QjWE5qb7Su9gpZbhOkedb4n6jCxSXN4Uj3rTI6ZDVnEcij-xX2fEsT5MOVF6p5dBTGVembYTd3nAyg7qqmslVIo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-05-13
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统（简称：CDG）是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，系统具有透明加密、主动加密、智能加密等多种加密方式，用户可根据部门涉密程度的不同（如核心部门和普通部门），部署力度轻重不一的梯度式文档加密防护，实现技术、管理、审计进行有机的结合，在内部构建起立体化的整体信息防泄露体系，使得成本、效率和安全三者达到平衡，实现电子文档的数据安全。亿赛通电子文档安全管理系统的UploadFileManagerService接口在鉴权过程中存在权限绕过和文件读取漏洞。攻击者可通过该接口构造绕过权限的恶意请求，任意读取系统中的任何文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#ESAFENET
