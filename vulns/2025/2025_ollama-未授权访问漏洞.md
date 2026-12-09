---
title: Ollama 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ollama
product: Ollama
published: '2025-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/10jXe20pguZZSjNvHNn-4mbAmagH5naFu8jasdY84y22IVXq7YEjkMm2gUYIjHgJPIkzWeiJhQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-CNVD-2025-04094.md
- https://xxhzx.web.hebust.edu.cn/wlaq/c90afee0b04d44498d2bd3d0345836c6.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-04094
- https://cloud.tencent.com/developer/article/2653713
- https://bbs.imbhj.com/t/topic/263
- https://blog.nsfocus.net/cnvd-2025-04094/
- https://github.com/PstarSec/AI-Ollama
- https://blog.c1gstudio.com/archives/2060
- https://usmacd.com/cn/ollama_unauthenticated/index.html
- https://www.leadsec.com.cn/News_detail/186.html
- https://blog.csdn.net/m0_66808441/article/details/146508671
- https://rivers.chaitin.cn/vuldb/8e879fda-69d0-488a-8d1e-67384e0ee7fa
- https://blog.imfht.com/2025/03/03/ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%EF%BC%8C%E5%8E%9F%E7%90%86%E9%98%B2%E6%8A%A4%E5%92%8C%E6%94%BB%E9%98%B2%E6%B4%9E%E5%AF%9F/
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
---

# Ollama 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/10jXe20pguZZSjNvHNn-4mbAmagH5naFu8jasdY84y22IVXq7YEjkMm2gUYIjHgJPIkzWeiJhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Ollama
- **收录日期**：2025-02-27
- **PoC 状态**：Not yet public

## 描述

Ollama 是一个开源的便于本地部署和运行 Llama 3、Mistral、Gemma 等大型语言模型的工具。据描述，由于 Ollama 的默认部署配置未强制启用身份认证机制，如果服务端口（默认11434）直接暴露于公网，则攻击者可直接访问高危接口，从而读取、下载或删除私有模型文件，并窃取敏感业务数据或滥用模型推理资源，如果 Ollama 以 Docker 部署，则攻击者可能通过恶意指令注入实现容器逃逸。
- 模型管理接口（拉取/删除模型文件）
- 模型推理接口（执行任意 Prompt 指令）
- 系统配置接口（篡改服务参数）

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-CNVD-2025-04094.md
- https://xxhzx.web.hebust.edu.cn/wlaq/c90afee0b04d44498d2bd3d0345836c6.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-04094
- https://cloud.tencent.com/developer/article/2653713
- https://bbs.imbhj.com/t/topic/263
- https://blog.nsfocus.net/cnvd-2025-04094/
- https://github.com/PstarSec/AI-Ollama
- https://blog.c1gstudio.com/archives/2060
- https://usmacd.com/cn/ollama_unauthenticated/index.html
- https://www.leadsec.com.cn/News_detail/186.html
- https://blog.csdn.net/m0_66808441/article/details/146508671
- https://rivers.chaitin.cn/vuldb/8e879fda-69d0-488a-8d1e-67384e0ee7fa
- https://blog.imfht.com/2025/03/03/ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%EF%BC%8C%E5%8E%9F%E7%90%86%E9%98%B2%E6%8A%A4%E5%92%8C%E6%94%BB%E9%98%B2%E6%B4%9E%E5%AF%9F/
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
