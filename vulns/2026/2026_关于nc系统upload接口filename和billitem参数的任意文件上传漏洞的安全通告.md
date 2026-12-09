---
title: 关于NC系统upload接口filename和billitem参数的任意文件上传漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC系统
published: '2026-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rwBPOhxUpqnNPfbITSTH-hZyQJ69mMdTpQoCe8jKVPJZC0MMpiPe4pl1xGlArG6PRevYBcyReRg7YIoCVs92pm0R97Fedzl-Bl77z_Cz0G7tLxEmtkyCCJjthsswts9oew6LO1tk5agvcljk8QYUs-i6CtpqfQFI
references:
- https://starmap.dbappsecurity.com.cn/info/6974
- https://cn-sec.com/archives/3094253.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3135973.html
---

# 关于NC系统upload接口filename和billitem参数的任意文件上传漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rwBPOhxUpqnNPfbITSTH-hZyQJ69mMdTpQoCe8jKVPJZC0MMpiPe4pl1xGlArG6PRevYBcyReRg7YIoCVs92pm0R97Fedzl-Bl77z_Cz0G7tLxEmtkyCCJjthsswts9oew6LO1tk5agvcljk8QYUs-i6CtpqfQFI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC系统
- **收录日期**：2026-06-08
- **PoC 状态**：Not yet public

## 描述

NC系统可利用/portal/pt/file/upload接口中的filename参数及billitem参数实现任意文件上传，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://starmap.dbappsecurity.com.cn/info/6974
- https://cn-sec.com/archives/3094253.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3135973.html
