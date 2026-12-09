---
title: ApiAdmin任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: ''
product: ApiAdmin
published: '2024-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FVHivB2t4tlcj2dEJrAby5DfzOAmLN0eQAVuYooiqg6HMECK7dhv4Ir5fOvkiylbZUMwUGBKau8jPQk
references:
- https://www.ddpoc.com/DVB-2024-7492.html
---

# ApiAdmin任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FVHivB2t4tlcj2dEJrAby5DfzOAmLN0eQAVuYooiqg6HMECK7dhv4Ir5fOvkiylbZUMwUGBKau8jPQk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：ApiAdmin
- **收录日期**：2024-07-15
- **PoC 状态**：Not yet public

## 描述

ApiAdmin是一个api管理后台系统，基于thinkphp开发。在国内有较高的知名度和使用率，github star 486, gitee star2.7k。 该应用存在前台的任意文件上传接口，可构造请求包，上传webshell文件并保存在任意路径，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7492.html
