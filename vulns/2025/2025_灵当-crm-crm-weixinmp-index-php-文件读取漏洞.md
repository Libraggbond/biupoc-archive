---
title: 灵当 CRM /crm/weixinmp/index.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 灵当
product: 灵当CRM
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YCJJgtg4Tlo2DXG5u25knOWoKQ560yteIWIvItQ2Fz58m4Wi-nRP04cwgrzDjppHpOV3w3rjMfIBVa1GX7DZ2cmpGqyCR67VTuj4Y8gqJzA
references:
- https://cn-sec.com/archives/3841834.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0462
- https://cve.imfht.com/detail/CVE-2025-0462
- https://cve.imfht.com/detail/CVE-2025-0463
- https://ddpoc.com/DVB-2024-8314.html
- https://cn-sec.com/archives/3265358.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3pdf.php%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 灵当 CRM /crm/weixinmp/index.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YCJJgtg4Tlo2DXG5u25knOWoKQ560yteIWIvItQ2Fz58m4Wi-nRP04cwgrzDjppHpOV3w3rjMfIBVa1GX7DZ2cmpGqyCR67VTuj4Y8gqJzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：灵当CRM
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

灵当 CRM 是由上海铃铛信息技术有限公司开发的一款适用于中小型企业的 CRM 软件。该漏洞存在于 灵当 CRM 的 /crm/weixinmp/index.php 文件中，攻击者可以通过构造恶意请求利用文件包含漏洞读取服务器上的任意文件，从而可能导致敏感信息泄露或进一步的服务器权限获取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3841834.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0462
- https://cve.imfht.com/detail/CVE-2025-0462
- https://cve.imfht.com/detail/CVE-2025-0463
- https://ddpoc.com/DVB-2024-8314.html
- https://cn-sec.com/archives/3265358.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3pdf.php%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
