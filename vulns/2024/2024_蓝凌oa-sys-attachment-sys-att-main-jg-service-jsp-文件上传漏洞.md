---
title: 蓝凌OA /sys/attachment/sys_att_main/jg_service.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,两高一弱
vendor: 蓝凌
product: 蓝凌OA
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m8Jw1GrvWm8i5I2DA97C6acF3cw6k-rZaHkRKGE7HnHWsxD6t-U0KyUdAEXRSDL5zFiz3IMWeqT6Ojo787n_yqNHE7fBikiI4scqXdcAPLxdHlsSnOV8UByn9QAZyg
references: []
---

# 蓝凌OA /sys/attachment/sys_att_main/jg_service.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m8Jw1GrvWm8i5I2DA97C6acF3cw6k-rZaHkRKGE7HnHWsxD6t-U0KyUdAEXRSDL5zFiz3IMWeqT6Ojo787n_yqNHE7fBikiI4scqXdcAPLxdHlsSnOV8UByn9QAZyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,两高一弱
- **影响产品**：蓝凌OA
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

蓝凌OA为新一代数字化生态OA平台，数字化向纵深发展，正加速构建产业互联网，对企业协作能力提出更高要求，蓝凌新一代生态型OA平台能够支撑办公数字化、管理智能化、应用平台化、组织生态化，赋能大中型组织更高效的内外协作与管理，支撑商业模式创新与转型发展。&nbsp;蓝凌OA /sys/attachment/sys_att_main/jg_service.jsp 接口存在任意文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
