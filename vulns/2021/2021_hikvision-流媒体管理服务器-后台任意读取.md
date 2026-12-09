---
title: HIKVISION 流媒体管理服务器 后台任意读取
cve: ''
severity: 高危
type: 任意文件下载
vendor: hikvision
product: HIKVISION
published: '2021-04-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CA1x7G7Vb3oMdVbALYLNrpslZ830rc5zyJCtMbVbOpnoq0Sr5XJwOK0-QaL42S19LcEP3Ren57npimDpszunTdopjwxROyNXOwDm5_27RFI
references:
- https://www.ddpoc.com/DVB-2021-2385.html
---

# HIKVISION 流媒体管理服务器 后台任意读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CA1x7G7Vb3oMdVbALYLNrpslZ830rc5zyJCtMbVbOpnoq0Sr5XJwOK0-QaL42S19LcEP3Ren57npimDpszunTdopjwxROyNXOwDm5_27RFI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：HIKVISION
- **收录日期**：2021-04-20
- **PoC 状态**：Not yet public

## 描述

HIKVISION 流媒体管理服务器 downFile.php的参数未经任何过滤，可以任意下载敏感文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2385.html
