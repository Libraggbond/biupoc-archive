---
title: IIS-PUT-GETSHELL任意文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: microsoft
product: IIS
published: '2022-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z-4UfuKKKMhm6cCDhnscy2apA3Bad7dx3ZWcP-pQ_d6cCMxp3zZp-D_naZ6BuCe5VMUtmyArCzBCfq8
references:
- https://www.ddpoc.com/DVB-2022-3919.html
---

# IIS-PUT-GETSHELL任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z-4UfuKKKMhm6cCDhnscy2apA3Bad7dx3ZWcP-pQ_d6cCMxp3zZp-D_naZ6BuCe5VMUtmyArCzBCfq8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：IIS
- **收录日期**：2022-10-26
- **PoC 状态**：Not yet public

## 描述

IIS Server在Web服务扩展中开启了WebDAV，配置了可以写入的权限，造成任意文件上传。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3919.html
