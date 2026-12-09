---
title: 'springblade-detect: SpringBlade 框架'
cve: ''
severity: 低危
type: ''
vendor: spring
product: springblade-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/springblade-detect.yaml
biupoc_url: https://poc.biu.life/ti/tXR3wAfq-p3G6TGK0sTHrMzpywlVGa2WTvejFeJN_cnJE-TiZg1Eig3IKNZsYodWeTrdK4FPdIwI
references:
- https://github.com/chillzhuang/SpringBlade
- http://www.aqtd.com/nd.jsp?id=6693
- https://blog.csdn.net/pz890123456/article/details/154670309
- https://comate.baidu.com/zh/page/8ztqi692bec
- https://deps.dev/maven/org.springblade%3Ablade-core-cloud/3.2.0
- https://zhuanlan.zhihu.com/p/589682828
- https://sns.bladex.cn/article-14966.html
- https://www.sxxdckj.com/cms/a/SpringBlade-an-quan-mo-shi-rao-guo-lou-dong.html
- https://gitee.com/smallc/SpringBlade/wikis/SpringBlade%E5%BC%80%E5%8F%91%E6%89%8B%E5%86%8C
- https://juejin.cn/post/7140981664489930759
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%20export-user%20SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://kuboard.cn/learning/k8s-practice/spring-blade/deploy/
- https://www.gitlink.org.cn/LonerMJ/SpringBlade
- https://cloud.tencent.com/developer/article/2517846
- https://www.sentinelone.com/vulnerability-database/cve-2025-70982/
- https://pentest-tools.com/vulnerabilities-exploits/springblade-information-leakage_22427
---

# springblade-detect: SpringBlade 框架

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tXR3wAfq-p3G6TGK0sTHrMzpywlVGa2WTvejFeJN_cnJE-TiZg1Eig3IKNZsYodWeTrdK4FPdIwI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springblade-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SpringBlade 是一个由商业级项目升级优化而来的SpringCloud分布式微服务架构、SpringBoot单体式微服务架构并存的综合型项目。</p><p>SpringBlade 框架存在默认SIGN_KEY，攻击者可利用漏洞获取用户账号密码日志等敏感信息。fofa: body="saber/iconfont.css" || body="Saber 将不能正常工作"||title="Sword Admin"||body="We're sorry but avue-data doesn't work"

## PoC

```yaml
id: springblade-detect

info:
  name: SpringBlade 框架
  author: zan8in
  severity: info
  verified: true
  description: |-
    SpringBlade 是一个由商业级项目升级优化而来的SpringCloud分布式微服务架构、SpringBoot单体式微服务架构并存的综合型项目。</p><p>SpringBlade 框架存在默认SIGN_KEY，攻击者可利用漏洞获取用户账号密码日志等敏感信息。
    fofa: body="saber/iconfont.css" || body="Saber 将不能正常工作"||title="Sword Admin"||body="We're sorry but avue-data doesn't work"
  tags: springblade,detect
  created: 2023/12/12

rules:
  r0:
    request:
      method: GET
      path: /#/login
      follow_redirects: true
    expression: |
      response.body.bcontains(b'saber/iconfont.css') || 
      response.body.bcontains(b'Saber 将不能正常工作') || 
      response.body.bcontains(b"We're sorry but avue-data doesn't work") || 
      response.body.ibcontains(b'<title>Sword Admin')
  r1:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: |
      response.body.bcontains(b'saber/iconfont.css') || 
      response.body.bcontains(b'Saber 将不能正常工作') || 
      response.body.bcontains(b"We're sorry but avue-data doesn't work") || 
      response.body.ibcontains(b'<title>Sword Admin')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_springblade-detect-springblade-框架.yaml`](../../pocs/2025/2025_springblade-detect-springblade-框架.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/springblade-detect.yaml
- https://github.com/chillzhuang/SpringBlade
- http://www.aqtd.com/nd.jsp?id=6693
- https://blog.csdn.net/pz890123456/article/details/154670309
- https://comate.baidu.com/zh/page/8ztqi692bec
- https://deps.dev/maven/org.springblade%3Ablade-core-cloud/3.2.0
- https://zhuanlan.zhihu.com/p/589682828
- https://sns.bladex.cn/article-14966.html
- https://www.sxxdckj.com/cms/a/SpringBlade-an-quan-mo-shi-rao-guo-lou-dong.html
- https://gitee.com/smallc/SpringBlade/wikis/SpringBlade%E5%BC%80%E5%8F%91%E6%89%8B%E5%86%8C
- https://juejin.cn/post/7140981664489930759
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%20export-user%20SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://kuboard.cn/learning/k8s-practice/spring-blade/deploy/
- https://www.gitlink.org.cn/LonerMJ/SpringBlade
- https://cloud.tencent.com/developer/article/2517846
- https://www.sentinelone.com/vulnerability-database/cve-2025-70982/
- https://pentest-tools.com/vulnerabilities-exploits/springblade-information-leakage_22427
