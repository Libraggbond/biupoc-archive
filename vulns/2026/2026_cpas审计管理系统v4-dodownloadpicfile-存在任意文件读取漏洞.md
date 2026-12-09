---
title: CPAS审计管理系统V4 doDownLoadPicFile 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: CPAS审计管理系统V4
published: '2026-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RtA7yBB7KJX8Ze_Savda1qVbc_CBXZZeefrN5y44HsuBSTJ7GgM82g9pAEjzCeiQmyojsLJyELC0Jto8cHAjNL5s0LTP1H9ajApTS5Dcejpexd0Rm7cjCgnCzKHaNApFhDQ7tQ
references:
- https://www.ddpoc.com/DVB-2026-11014.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144734176
- https://www.hacktwohub.com/4935.html
- https://cn-sec.com/archives/3594975.html
- https://download.csdn.net/blog/column/12739731/144745617
---

# CPAS审计管理系统V4 doDownLoadPicFile 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RtA7yBB7KJX8Ze_Savda1qVbc_CBXZZeefrN5y44HsuBSTJ7GgM82g9pAEjzCeiQmyojsLJyELC0Jto8cHAjNL5s0LTP1H9ajApTS5Dcejpexd0Rm7cjCgnCzKHaNApFhDQ7tQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：CPAS审计管理系统V4
- **收录日期**：2026-03-24
- **PoC 状态**：Not yet public

## 描述

攻击者可以通过构造特定请求绕过文件路径校验，读取系统中任意文件的内容，从而可能获取敏感配置信息、日志或者其他重要数据，对系统安全性与数据保密性构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11014.html
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8C%97%E4%BA%AC%E5%8F%8B%E6%95%B0%E8%81%9A%E7%A7%91%E6%8A%80/CPAS%E5%AE%A1%E8%AE%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144734176
- https://www.hacktwohub.com/4935.html
- https://cn-sec.com/archives/3594975.html
- https://download.csdn.net/blog/column/12739731/144745617
