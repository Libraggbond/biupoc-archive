---
title: 海康威视综合安防管理平台 clusters接口 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fs9nREyrOHXAMkg2Af_LqadjzBNRq4JFB0ifTtQjMsC2QAa9-WaU7u0YDTMGp7Ixv0-guSsqtgdO9ldFuN-UWIxTFKMbPQ4Gv0uuGhlz2aIFykNG9KjmKPSrn5N8ymc_VmjVlSg9vg
references: []
---

# 海康威视综合安防管理平台 clusters接口 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fs9nREyrOHXAMkg2Af_LqadjzBNRq4JFB0ifTtQjMsC2QAa9-WaU7u0YDTMGp7Ixv0-guSsqtgdO9ldFuN-UWIxTFKMbPQ4Gv0uuGhlz2aIFykNG9KjmKPSrn5N8ymc_VmjVlSg9vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防管理平台中的 /clusterMgr/clusters/ssl/file 接口存在任意文件上传漏洞。攻击者可以通过发送特制的POST请求，利用该接口上传包含恶意代码的文件（例如JSP文件），并在服务器上执行该文件。由于缺乏对上传文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
