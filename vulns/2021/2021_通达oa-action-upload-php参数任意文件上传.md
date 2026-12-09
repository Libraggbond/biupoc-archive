---
title: 通达OA action_upload.php参数任意文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: 通达
product: 通达OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iSQO4k0m7_vNfe6LKFgc2sn3jB7vOo78ZSiZn4Hb5rAw6ctmlzkEqZAeFSk9BXgyvIppjkRC1jvaP0odLCLX5i2VPP_hy7VV8lT6l8A
references:
- https://www.ddpoc.com/DVB-2021-2152.html
---

# 通达OA action_upload.php参数任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iSQO4k0m7_vNfe6LKFgc2sn3jB7vOo78ZSiZn4Hb5rAw6ctmlzkEqZAeFSk9BXgyvIppjkRC1jvaP0odLCLX5i2VPP_hy7VV8lT6l8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：通达OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

通达某版本在/module/ueditor/php/action_upload.php允许上传文件，并且允许自定义上传文件的路径和后缀名，导致攻击者可以任意文件上传，获取服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2152.html
