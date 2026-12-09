---
title: 通达oa_PDFServer.php参数任意文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: 通达
product: 通达OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IWxQBKnha7qkMg3dYOkIx2X8cwKD2tKG34cKBYYNYl6JgNgvfdxBLFk-eUpzMWsS1GWPF901U0BpdKVZKsouxLK6rcovtkAYLw
references:
- https://www.ddpoc.com/DVB-2021-2151.html
---

# 通达oa_PDFServer.php参数任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IWxQBKnha7qkMg3dYOkIx2X8cwKD2tKG34cKBYYNYl6JgNgvfdxBLFk-eUpzMWsS1GWPF901U0BpdKVZKsouxLK6rcovtkAYLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：通达OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

通达OA11.6某个小版本在/module/ISignature/PDFServer.php文件允许不登陆直接进行访问，并且允许对上传的文件进行自定义重命名，导致可以通过此文件进行任意文件上传，获取网站服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2151.html
