---
title: 积木报表 /jmreport/queryFieldBySql 路径存在SSTI命令执行
cve: ''
severity: 严重
type: SSTI
vendor: ''
product: 积木报表
published: '2023-09-11 14:34:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VwhkpOlkkHOd0Ra18bJsdJv2uMyiiuPuxfK0SgSfTWtwu6VP_aHRuEIj8ek1MT2rgJNshvl5pOpz3Ca5Ps1kGkwhD8wWN6sUCbo-Akwif5cE9RmI0EaFXCisKWarXA
references:
- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://blog.csdn.net/murphysec/article/details/132335872
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-SSTI-CVE-2023-4450.md
- https://juejin.cn/post/7267937496482529337
- https://whoopsunix.com/docs/java/named%20module/
- https://c0olw.github.io/2023/08/15/JeecgBoot-SSTI%E4%BB%A5%E5%8F%8AJDBC-RCE/
- https://github.com/vulhub/vulhub/blob/master/jimureport/CVE-2023-4450/README.md
- https://blog.certcube.com/jeecgboot-jimureport-ssti-rce-cve-2023-4450/
- https://zhi.oscs1024.com/4711.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/JimuReport%20FreeMarker%20%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%20CVE-2023-4450.md
---

# 积木报表 /jmreport/queryFieldBySql 路径存在SSTI命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VwhkpOlkkHOd0Ra18bJsdJv2uMyiiuPuxfK0SgSfTWtwu6VP_aHRuEIj8ek1MT2rgJNshvl5pOpz3Ca5Ps1kGkwhD8wWN6sUCbo-Akwif5cE9RmI0EaFXCisKWarXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SSTI
- **影响产品**：积木报表
- **收录日期**：2023-09-11 14:34:31
- **PoC 状态**：Not yet public

## 描述

其中JeecgBoot使用的积木报表组件，在/jmreport/queryFieldBySql 接口存在SQL注入漏洞，由于使用 Freemarker 处理了传入的sql语句，导致可以进行模版注入(SSTI) 执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://blog.csdn.net/murphysec/article/details/132335872
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-SSTI-CVE-2023-4450.md
- https://juejin.cn/post/7267937496482529337
- https://whoopsunix.com/docs/java/named%20module/
- https://c0olw.github.io/2023/08/15/JeecgBoot-SSTI%E4%BB%A5%E5%8F%8AJDBC-RCE/
- https://github.com/vulhub/vulhub/blob/master/jimureport/CVE-2023-4450/README.md
- https://blog.certcube.com/jeecgboot-jimureport-ssti-rce-cve-2023-4450/
- https://zhi.oscs1024.com/4711.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/JimuReport%20FreeMarker%20%E6%9C%8D%E5%8A%A1%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%20CVE-2023-4450.md
