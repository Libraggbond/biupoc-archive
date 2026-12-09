---
title: 美特CRM /common/jsp/upload3.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 美特
product: 美特CRM
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d_FzYKbQVtT0F0izFH-0FeHAn8YpsPoCm5CqIiS510SpVzkyQ9K8BLTwHMtvnHPzBieZ8yfz8n8b9LjLLGH2V0lLJ5wJrCfxbQzXy7k
references:
- https://cn-sec.com/archives/4089270.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/metasoft-mobileupload-fileupload-rce.html
- https://cn-sec.com/archives/tag/crm/page/4
- https://avd.aliyun.com/detail?id=AVD-2021-699364
---

# 美特CRM /common/jsp/upload3.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d_FzYKbQVtT0F0izFH-0FeHAn8YpsPoCm5CqIiS510SpVzkyQ9K8BLTwHMtvnHPzBieZ8yfz8n8b9LjLLGH2V0lLJ5wJrCfxbQzXy7k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：美特CRM
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

美特CRM /common/jsp/upload3.jsp 接口存在任意文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4089270.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/metasoft-mobileupload-fileupload-rce.html
- https://cn-sec.com/archives/tag/crm/page/4
- https://avd.aliyun.com/detail?id=AVD-2021-699364
