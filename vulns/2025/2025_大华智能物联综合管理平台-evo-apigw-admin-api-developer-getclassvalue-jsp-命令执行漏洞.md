---
title: 大华智能物联综合管理平台 /evo-apigw/admin/API/Developer/GetClassValue.jsp 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 大华
product: 大华智能物联综合管理平台
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SSmhKlQXkv2r6wV-03aKGVHtaFgqYoVEnrmwQmwWziNLte-d47ppbf5AiLsx2Of93glYMVHqMQqbwSvUfF7wXVpwGMtIKQ4uYPjwXExNLrO2zEdvZhTJgym-jU5cwd7gZdR2mhoncpIJwf7JLE_j6hmI-R0qO-iVYhU8tB4KTl9IvVc
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0GetClassValue.jsp%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/tongshuang2022/dahua_GetClassValue_rce
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://zhuanlan.zhihu.com/p/16825800553
- https://bbs.chaitin.cn/topic/3228
- https://inc.xmu.edu.cn/info/1041/8321.htm
- https://cn-sec.com/archives/4469895.html
- https://pentest-tools.com/vulnerabilities-exploits/dahua-getclassvalue-remote-code-execution_27295
- https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/dahua-icc-getclassvalue-rce.yaml
- https://s4e.io/tools/dahua-intelligent-iot-integrated-management-platform-remote-code-execution
---

# 大华智能物联综合管理平台 /evo-apigw/admin/API/Developer/GetClassValue.jsp 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SSmhKlQXkv2r6wV-03aKGVHtaFgqYoVEnrmwQmwWziNLte-d47ppbf5AiLsx2Of93glYMVHqMQqbwSvUfF7wXVpwGMtIKQ4uYPjwXExNLrO2zEdvZhTJgym-jU5cwd7gZdR2mhoncpIJwf7JLE_j6hmI-R0qO-iVYhU8tB4KTl9IvVc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：大华智能物联综合管理平台
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

大华智能物联综合管理平台是一款集成多项业务管理功能的智能物联基础软件，广泛应用于智能园区和商业综合体等场景。该平台通过融合大华在安防和智能化领域的专业经验和前沿技术，集成视频、门禁、报警、停车场、考勤、访客、可视对讲等多个业务子系统，为客户提供一套集成、高效、开放、灵活可扩展、可定制的平台软件产品。该平台的GetClassValue.jsp接口存在远程代码执行漏洞，未经身份验证的攻击者可以通过该接口发送特制请求，远程执行任意命令，获取系统权限，可能导致敏感信息泄露、系统被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0GetClassValue.jsp%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/tongshuang2022/dahua_GetClassValue_rce
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://zhuanlan.zhihu.com/p/16825800553
- https://bbs.chaitin.cn/topic/3228
- https://inc.xmu.edu.cn/info/1041/8321.htm
- https://cn-sec.com/archives/4469895.html
- https://pentest-tools.com/vulnerabilities-exploits/dahua-getclassvalue-remote-code-execution_27295
- https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/dahua-icc-getclassvalue-rce.yaml
- https://s4e.io/tools/dahua-intelligent-iot-integrated-management-platform-remote-code-execution
