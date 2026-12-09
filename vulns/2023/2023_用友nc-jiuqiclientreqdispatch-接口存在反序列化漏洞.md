---
title: 用友NC JiuQiClientReqDispatch 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JzgxYPIhQZBxGJln78WqGARbMnN55_sehZVnmJ3TvfSremVk8ULbmbASb0Nr_mXQ1VYNdl9LihHuN9iI-BBUbXRB4rJklLtrAm1Jujq52DL8_E3AY0Vr-4U
references:
- https://cn-sec.com/archives/2930054.html
- https://blog.csdn.net/m0_46699477/article/details/129997910
- https://github.com/qi4L/yongyouScan-go
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://github.com/gobysec/GobyVuls/blob/master/CVD-2023-2177.md
- https://cn-sec.com/archives/3885822.html
---

# 用友NC JiuQiClientReqDispatch 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JzgxYPIhQZBxGJln78WqGARbMnN55_sehZVnmJ3TvfSremVk8ULbmbASb0Nr_mXQ1VYNdl9LihHuN9iI-BBUbXRB4rJklLtrAm1Jujq52DL8_E3AY0Vr-4U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

用友NC是为集团与行业企业提供的全线管理软件产品。用友NC JiuQiClientReqDispatch路由，其中存在反序列化导致命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2930054.html
- https://blog.csdn.net/m0_46699477/article/details/129997910
- https://github.com/qi4L/yongyouScan-go
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://github.com/gobysec/GobyVuls/blob/master/CVD-2023-2177.md
- https://cn-sec.com/archives/3885822.html
