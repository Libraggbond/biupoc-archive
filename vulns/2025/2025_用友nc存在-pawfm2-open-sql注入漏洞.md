---
title: 用友NC存在 PaWfm2/open SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NGaG88OC2ompLJKO1iPF0r2C731DpqN0Vn_ha8ZlrNd7lS8N4uPwhbkeGsnhFpSUghmnEDTLDXOmnYkdgD5gKVa9hth9
references:
- https://www.ddpoc.com/DVB-2025-10142.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/k3ppf0r/2024-PocLib
- https://mdr.skyeye.qianxin.com/forum/share/3058
- https://blog.csdn.net/shangguanliubei/article/details/140662626
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-PaWfm-sqli.yaml
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 用友NC存在 PaWfm2/open SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NGaG88OC2ompLJKO1iPF0r2C731DpqN0Vn_ha8ZlrNd7lS8N4uPwhbkeGsnhFpSUghmnEDTLDXOmnYkdgD5gKVa9hth9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-09-04
- **PoC 状态**：Not yet public

## 描述

用友NC /portal/pt/PaWfm2/接口处存在SQL注入漏洞，攻击者可构造恶意请求获取敏感信息内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10142.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/k3ppf0r/2024-PocLib
- https://mdr.skyeye.qianxin.com/forum/share/3058
- https://blog.csdn.net/shangguanliubei/article/details/140662626
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-PaWfm-sqli.yaml
- https://github.com/Mr-xn/Penetration_Testing_POC
