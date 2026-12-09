---
title: Go-fastdfs /group1/reload 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问,AI
vendor: ''
product: Go fastdfs
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ju2LzytECQ88sWBzwT9-MGl85R-ZDFbL1JGNdV3nYcNcBvoI1wYbKgvddQEoEogAOXMDBiewqron5eXgiqbUqtEM_jqWO_bgx0w
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Go-fastdfs-GetClientIp-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/17702
- https://cn-sec.com/archives/4784435.html
- https://github.com/sjqzhang/go-fastdfs/blob/master/README-en.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
---

# Go-fastdfs /group1/reload 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ju2LzytECQ88sWBzwT9-MGl85R-ZDFbL1JGNdV3nYcNcBvoI1wYbKgvddQEoEogAOXMDBiewqron5eXgiqbUqtEM_jqWO_bgx0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问,AI
- **影响产品**：Go fastdfs
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

Go-fastdfs 的 GetClientIp 方法存在 X-Forwarded-For (XFF) 头绕过漏洞，攻击者可以通过伪造 XFF 头，绕过接口调用限制，未授权调用接口，获取配置文件等敏感信息，甚至执行修改配置文件等操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Go-fastdfs-GetClientIp-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/17702
- https://cn-sec.com/archives/4784435.html
- https://github.com/sjqzhang/go-fastdfs/blob/master/README-en.md
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
