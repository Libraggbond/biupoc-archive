---
title: 方正畅享全媒体新闻采编系统 /newsedit/report/reportCenter.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 方正
product: 方正畅享全媒体新闻采编系统
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lbQu129nwwY7Wjj2taC7KdQ9dZo1FSjlIrjoZLyEkrXffYGRXKw4uQGh_BNpVuGo-V7mKRn-J7VrAp9uu8xcYzLUvNYh-EMPoMim12RL6L-lnNuwlcTxHsfJ0B_mQrTftak8zfzz6C_i6H-C0nC3wg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FreportCenter.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548048.html
- https://cn-sec.com/archives/3645158.html
- https://cn-sec.com/archives/3531378.html
- https://avd.aliyun.com/detail?id=AVD-2025-2117
- https://cve.imfht.com/detail/CVE-2025-2117
- http://www.aqtd.com/nd.jsp?id=7624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08014
---

# 方正畅享全媒体新闻采编系统 /newsedit/report/reportCenter.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lbQu129nwwY7Wjj2taC7KdQ9dZo1FSjlIrjoZLyEkrXffYGRXKw4uQGh_BNpVuGo-V7mKRn-J7VrAp9uu8xcYzLUvNYh-EMPoMim12RL6L-lnNuwlcTxHsfJ0B_mQrTftak8zfzz6C_i6H-C0nC3wg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：方正畅享全媒体新闻采编系统
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

方正畅享全媒体新闻采编系统是一款智能化融合媒体业务平台，涵盖新闻生产的多个环节。该系统的reportCenter.do接口存在SQL注入漏洞，未经身份验证的攻击者可以通过该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至可能在高权限下执行命令，获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FreportCenter.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3548048.html
- https://cn-sec.com/archives/3645158.html
- https://cn-sec.com/archives/3531378.html
- https://avd.aliyun.com/detail?id=AVD-2025-2117
- https://cve.imfht.com/detail/CVE-2025-2117
- http://www.aqtd.com/nd.jsp?id=7624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08014
