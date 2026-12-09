---
title: Ollama 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ollama
product: Ollama
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6KN_CLNwDANerinv7hfhlnLJRJfFQCFSM3SMmrZ73v7TkxW6hPrAEo9G17nOQ_t0-FNafMyAzfU-tg
references:
- https://www.wiz.io/blog/probllama-ollama-vulnerability-cve-2024-37032
- https://www.sonarsource.com/blog/ollama-remote-code-execution-securing-the-code-that-runs-llms
- https://www.imperva.com/blog/hijacking-ollamas-signed-installer-for-code-execution/
- https://github.com/advisories/GHSA-vq2g-prvr-rgr4
- https://pentest-tools.com/vulnerabilities-exploits/ollama-remote-code-execution_22942
- https://fuzzinglabs.com/ollama-vulnerable-instances/
- https://feedly.com/cve/vendors/ollama
- https://nvd.nist.gov/vuln/detail/CVE-2024-37032
- https://github.com/jakabakos/CVE-2024-37032-Ollama-RCE
- https://www.vicarius.io/vsociety/posts/probllama-in-ollama-a-tale-of-a-yet-another-rce-vulnerability-cve-2024-37032
- https://www.ctfiot.com/227406.html
- https://blog.csdn.net/HLi1219/article/details/140826243
- https://cloud.tencent.com/developer/article/2656367
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E8%87%B4%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-37032.md
---

# Ollama 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6KN_CLNwDANerinv7hfhlnLJRJfFQCFSM3SMmrZ73v7TkxW6hPrAEo9G17nOQ_t0-FNafMyAzfU-tg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Ollama
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

Ollama是Ollama开源的一个可以在本地启动并运行的大型语言模型。 Ollama 0.1.34之前版本存在安全漏洞，该漏洞源于在获取模型路径时不验证摘要的格式，会错误处理测试用例。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wiz.io/blog/probllama-ollama-vulnerability-cve-2024-37032
- https://www.sonarsource.com/blog/ollama-remote-code-execution-securing-the-code-that-runs-llms
- https://www.imperva.com/blog/hijacking-ollamas-signed-installer-for-code-execution/
- https://github.com/advisories/GHSA-vq2g-prvr-rgr4
- https://pentest-tools.com/vulnerabilities-exploits/ollama-remote-code-execution_22942
- https://fuzzinglabs.com/ollama-vulnerable-instances/
- https://feedly.com/cve/vendors/ollama
- https://nvd.nist.gov/vuln/detail/CVE-2024-37032
- https://github.com/jakabakos/CVE-2024-37032-Ollama-RCE
- https://www.vicarius.io/vsociety/posts/probllama-in-ollama-a-tale-of-a-yet-another-rce-vulnerability-cve-2024-37032
- https://www.ctfiot.com/227406.html
- https://blog.csdn.net/HLi1219/article/details/140826243
- https://cloud.tencent.com/developer/article/2656367
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E8%87%B4%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-37032.md
