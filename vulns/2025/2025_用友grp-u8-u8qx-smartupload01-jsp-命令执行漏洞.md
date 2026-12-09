---
title: 用友GRP U8 /u8qx/SmartUpload01.jsp 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,两高一弱2025
vendor: 用友
product: 用友GRP U8
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DE62A6MkcOarWo4ZPKmf2-iMyTrt4KsdbrRjT3rbjj4aZhDjy8tQB4dq1nynG7tpNymgpKSe5JfbTGecMApgFfsq5zW6snt_H8uRTkBZpd3j4w
references:
- https://blog.csdn.net/qq_36618918/article/details/135199281
- https://www.xway.cn/bug/vulnerability.php?id=112&page=3
- https://www.ufida168.com/news/1543.html
- https://www.ufida168.com/support_detail/1719.html
- https://www.ddpoc.com/DVB-2023-5441.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-FileUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
---

# 用友GRP U8 /u8qx/SmartUpload01.jsp 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DE62A6MkcOarWo4ZPKmf2-iMyTrt4KsdbrRjT3rbjj4aZhDjy8tQB4dq1nynG7tpNymgpKSe5JfbTGecMApgFfsq5zW6snt_H8uRTkBZpd3j4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,两高一弱2025
- **影响产品**：用友GRP U8
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

用友GRP U8 是一款企业管理软件，该漏洞存在于其文件上传功能中，攻击者可以通过上传特制的文件，执行恶意代码，实现服务器的远程控制，进而可能造成敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135199281
- https://www.xway.cn/bug/vulnerability.php?id=112&page=3
- https://www.ufida168.com/news/1543.html
- https://www.ufida168.com/support_detail/1719.html
- https://www.ddpoc.com/DVB-2023-5441.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-FileUpload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
