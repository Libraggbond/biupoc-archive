---
title: 绿盟ADS postrev.php 存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 绿盟
product: 绿盟ADS
published: '2025-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a2tvuUKfnITQAsoVx9wZIo5_JaETS3P7yyVwheiZ4mWgkrB10G_UkE_LlZpqLONYzQzvHEx9Dt1R_y9D62H8LgvMfWC8STM4AlBiVWIuAg
references:
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1904&id=7066&type=fd2&fileurl=/uploadfile/2023/0830/20230830025428931.pdf&filename=%E8%AF%B4%E6%98%8E%E4%B9%A6_SAC-SIG-2023080401-2023082216
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/netuseradministrator/netuseradministrator.github.io
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
---

# 绿盟ADS postrev.php 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a2tvuUKfnITQAsoVx9wZIo5_JaETS3P7yyVwheiZ4mWgkrB10G_UkE_LlZpqLONYzQzvHEx9Dt1R_y9D62H8LgvMfWC8STM4AlBiVWIuAg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：绿盟ADS
- **收录日期**：2025-09-11
- **PoC 状态**：Not yet public

## 描述

绿盟ADS postrev.php 存在远程命令执行漏洞，攻击者可以利用该漏洞执行任意命令，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1904&id=7066&type=fd2&fileurl=/uploadfile/2023/0830/20230830025428931.pdf&filename=%E8%AF%B4%E6%98%8E%E4%B9%A6_SAC-SIG-2023080401-2023082216
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/netuseradministrator/netuseradministrator.github.io
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
