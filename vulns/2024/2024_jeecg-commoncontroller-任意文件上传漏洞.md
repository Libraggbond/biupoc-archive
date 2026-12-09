---
title: Jeecg commonController 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: jeecg
product: Jeecg
published: '2024-04-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pSBRX-GEZ8MokDvrso6to4rx-U1JgZ_5Mdcp-ET581pGPkaJ3T7Hf_stzar6jhakdyH-FE99SIDKL24Yy5crhTQrjy9fT0gsfZw
references:
- https://www.ddpoc.com/DVB-2024-6632.html
---

# Jeecg commonController 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pSBRX-GEZ8MokDvrso6to4rx-U1JgZ_5Mdcp-ET581pGPkaJ3T7Hf_stzar6jhakdyH-FE99SIDKL24Yy5crhTQrjy9fT0gsfZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：Jeecg
- **收录日期**：2024-04-05
- **PoC 状态**：Not yet public

## 描述

JEECG(J2EE Code Generation) 是开源的代码生成平台，目前官方已停止维护。由于 /api 接口鉴权时未过滤路径遍历，攻击者可构造包含../ 的url绕过鉴权。攻击者可构造恶意请求利用 commonController 接口进行文件上传攻击实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6632.html
