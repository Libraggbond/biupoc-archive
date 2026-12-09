---
title: 大华智能物联综合管理平台 GetClassValue 存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 大华
product: 大华智能物联综合管理平台
published: '2025-01-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E-k1K02W5LK_IOliPHvhOlLm0Rr9Ktn9T4j-tEoXkvkfUvH--8tZHEkydoNrXIagW-v2QxpLzyuB01E3p_-4QdtDZCill25vYQCtwWNyuOEG-ukYd2F0cecdAdnE5nMdsv7me2hf5Qg_joE1
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0GetClassValue.jsp%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://inc.xmu.edu.cn/info/1041/8321.htm
- https://bbs.chaitin.cn/topic/3228
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/dahua/dahua-icc-getclassvalue-rce.yaml
- https://zhuanlan.zhihu.com/p/16825800553
- https://jiketo.com/post/8110.html
- https://comate.baidu.com/zh/page/d52usn0ek14
- https://cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://github.com/tongshuang2022/dahua_GetClassValue_rce
- https://pentest-tools.com/vulnerabilities-exploits/dahua-getclassvalue-remote-code-execution_27295
---

# 大华智能物联综合管理平台 GetClassValue 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E-k1K02W5LK_IOliPHvhOlLm0Rr9Ktn9T4j-tEoXkvkfUvH--8tZHEkydoNrXIagW-v2QxpLzyuB01E3p_-4QdtDZCill25vYQCtwWNyuOEG-ukYd2F0cecdAdnE5nMdsv7me2hf5Qg_joE1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：大华智能物联综合管理平台
- **收录日期**：2025-01-02
- **PoC 状态**：Not yet public

## 描述

浙江大华技术股份有限公司智能物联综合管理平台是一款智慧物业APP，可让用户随时随地与家庭或企业保持联系，该系统 GetClassValue存在远程代码执行漏洞，攻击者可通过漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0GetClassValue.jsp%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://inc.xmu.edu.cn/info/1041/8321.htm
- https://bbs.chaitin.cn/topic/3228
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/dahua/dahua-icc-getclassvalue-rce.yaml
- https://zhuanlan.zhihu.com/p/16825800553
- https://jiketo.com/post/8110.html
- https://comate.baidu.com/zh/page/d52usn0ek14
- https://cnvd.org.cn/flaw/show/CNVD-2025-00420
- https://github.com/tongshuang2022/dahua_GetClassValue_rce
- https://pentest-tools.com/vulnerabilities-exploits/dahua-getclassvalue-remote-code-execution_27295
