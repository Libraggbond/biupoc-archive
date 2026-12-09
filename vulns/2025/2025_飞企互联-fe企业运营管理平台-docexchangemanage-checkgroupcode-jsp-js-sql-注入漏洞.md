---
title: 飞企互联-FE企业运营管理平台 /docexchangeManage/checkGroupCode.jsp;.js SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: 飞企互联
product: FE企业运营管理平台
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-mDzfjTl1f32MwpA6s0yde-K2PhA1w0OPDFQ2Y7WRMfNr-ChCalnbKEInczoGWgSDLg1d-fC3jXYJ5Ng-rbX6Uj8-MsFeWNSc-x-KuG4yKpfOaY6YXkjhSUlKw8sbC5_JkIV0tScNtj9C0SJLpEnaAHnuUWx0NvWh4YJ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0checkGroupCode.js%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2929707.html
- https://www.ddpoc.com/DVB-2024-7341.html
- https://cn-sec.com/archives/2895305.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/fei-qi-hu-lian-feqi-ye-yun-ying-guan-li-ping-tai-treexml.jsp-sqlzhu-ru
---

# 飞企互联-FE企业运营管理平台 /docexchangeManage/checkGroupCode.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-mDzfjTl1f32MwpA6s0yde-K2PhA1w0OPDFQ2Y7WRMfNr-ChCalnbKEInczoGWgSDLg1d-fC3jXYJ5Ng-rbX6Uj8-MsFeWNSc-x-KuG4yKpfOaY6YXkjhSUlKw8sbC5_JkIV0tScNtj9C0SJLpEnaAHnuUWx0NvWh4YJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：FE企业运营管理平台
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

飞企互联-FE企业运营管理平台是一款集协作、管理、运营于一体的企业级管理平台。该平台的 /docexchangeManage/checkGroupCode.jsp;.js 接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏性操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0checkGroupCode.js%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2929707.html
- https://www.ddpoc.com/DVB-2024-7341.html
- https://cn-sec.com/archives/2895305.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0publicData.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/fei-qi-hu-lian-feqi-ye-yun-ying-guan-li-ping-tai-treexml.jsp-sqlzhu-ru
