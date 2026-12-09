---
title: 美特 CRM /common/jsp/upload.jsp 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,HW-2025,AI
vendor: 美特
product: 美特CRM
published: '2025-07-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/89Pzb-bXz0M0skwj4jpEXPV0wO78VF0CRwojnKBdgScETwwOkgXjbD8u_QFzdv-PDwlqkmiJswNs9NA-tE-CAxUH4v9KBxOYaNy-UK0
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2062.html
- https://avd.aliyun.com/detail?id=AVD-2021-699364
---

# 美特 CRM /common/jsp/upload.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/89Pzb-bXz0M0skwj4jpEXPV0wO78VF0CRwojnKBdgScETwwOkgXjbD8u_QFzdv-PDwlqkmiJswNs9NA-tE-CAxUH4v9KBxOYaNy-UK0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,HW-2025,AI
- **影响产品**：美特CRM
- **收录日期**：2025-07-28
- **PoC 状态**：Not yet public

## 描述

美特 CRM 是一款客户关系管理系统，旨在帮助企业管理客户信息和业务流程。在目标系统中，/common/jsp/upload.jsp 存在未授权的文件上传漏洞。攻击者可以通过该漏洞上传恶意文件（如 webshell），从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-48512
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2062.html
- https://avd.aliyun.com/detail?id=AVD-2021-699364
