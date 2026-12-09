---
title: Hoverfly /api/v2/simulation 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Hoverfly
published: '2024-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6cNHVXkT2q3F-5ql2BOeuLN7IG0TJP6VLl_DrggJCvez7zjQN-24flaAbE-Yl2RQ1Y64tgftyixqT1Yl56Y8EdnShEiBQIv4rgakgVT6RQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-45388
- https://github.com/SpectoLabs/hoverfly/security/advisories/GHSA-6xx4-x46f-f897
- https://www.cnblogs.com/hetianlab/p/18461705
- https://zone.huoxian.cn/d/2941-hoverfly-apiv2simulation-cve-2024-45388
- https://avd.aliyun.com/detail?id=AVD-2024-45388
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Hoverfly/Hoverfly%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3simulation%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CVE-2024-45388).md
- https://blog.csdn.net/2401_88755455/article/details/144935962
- https://cn-sec.com/archives/3145642.html
---

# Hoverfly /api/v2/simulation 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6cNHVXkT2q3F-5ql2BOeuLN7IG0TJP6VLl_DrggJCvez7zjQN-24flaAbE-Yl2RQ1Y64tgftyixqT1Yl56Y8EdnShEiBQIv4rgakgVT6RQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Hoverfly
- **收录日期**：2024-09-09
- **PoC 状态**：Not yet public

## 描述

Hoverfly是SpectoLabs开源的一种轻量级的开源 API 模拟工具。 Hoverfly v1.10.3之前版本存在安全漏洞。攻击者利用该漏洞可以从服务器读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-45388
- https://github.com/SpectoLabs/hoverfly/security/advisories/GHSA-6xx4-x46f-f897
- https://www.cnblogs.com/hetianlab/p/18461705
- https://zone.huoxian.cn/d/2941-hoverfly-apiv2simulation-cve-2024-45388
- https://avd.aliyun.com/detail?id=AVD-2024-45388
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Hoverfly/Hoverfly%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3simulation%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CVE-2024-45388).md
- https://blog.csdn.net/2401_88755455/article/details/144935962
- https://cn-sec.com/archives/3145642.html
