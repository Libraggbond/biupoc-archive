---
title: 用友crm任意文件上传getshell
cve: ''
severity: 严重
type: 任意文件上传
vendor: 用友
product: 用友crm
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MuhG8Ydjjj7tnRpOM76nny89yb3KBtRsYtaam80GVUMBO9cKlhwq33Q6NsDasqGwsHrNwKTqbvyzknP-yHw
references:
- https://www.ddpoc.com/DVB-2021-2208.html
---

# 用友crm任意文件上传getshell

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MuhG8Ydjjj7tnRpOM76nny89yb3KBtRsYtaam80GVUMBO9cKlhwq33Q6NsDasqGwsHrNwKTqbvyzknP-yHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：用友crm
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

yongyou_crm getemaildata.php 接口处可以上传任意文件，造成任意命令执行，进而获得服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2208.html
