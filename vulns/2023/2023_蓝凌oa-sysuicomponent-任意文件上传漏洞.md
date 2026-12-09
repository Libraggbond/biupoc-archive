---
title: 蓝凌OA sysUiComponent 任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: landray
product: 蓝凌EKP
published: '2023-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PbMYt8eFuumxIXW89qO14QnzaduN4LxSMoicTTWmUciWfHsV1x-MacyK9nzc9FRP3iUb556-kUD5mYTR2Jjr9_2WoPURR0Rvm4s_
references:
- https://www.ddpoc.com/DVB-2023-5487.html
---

# 蓝凌OA sysUiComponent 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PbMYt8eFuumxIXW89qO14QnzaduN4LxSMoicTTWmUciWfHsV1x-MacyK9nzc9FRP3iUb556-kUD5mYTR2Jjr9_2WoPURR0Rvm4s_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：蓝凌EKP
- **收录日期**：2023-11-17
- **PoC 状态**：Not yet public

## 描述

蓝凌OA sysUiComponent接口处存在任意文件上传漏洞，未经过身份认证的攻击者可通过构造压缩文件上传恶意后门文件，远程命令执行，获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5487.html
