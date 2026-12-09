---
title: 'insecure-cors-configuration: 不安全的 CORS 配置漏洞'
cve: ''
severity: 中危
type: ''
vendor: ''
product: insecure-cors-configuration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/insecure-cors-configuration.yaml
biupoc_url: https://poc.biu.life/ti/Nah4Di_l6xLOn02JNUpPJTE7guz2humlQonacuyOr7GoxbSNKukxR1fwrT-lsB-hapFxnmBd62Noe5Nzl6IKVByP5-g99GC9C9qR4CyIFsjF8ho
references:
- https://nosec.org/m/share/2440.html
- https://research.qianxin.com/archives/290
- https://zhuanlan.zhihu.com/p/86626693
- https://www.cnblogs.com/wenyoudo/p/14862701.html
- https://yinwc.github.io/2020/11/20/%E6%B7%B1%E5%85%A5%E7%90%86%E8%A7%A3CORS%E6%BC%8F%E6%B4%9E/
- https://comate.baidu.com/zh/page/b2y8sdpetny
- https://blog.csdn.net/BHSZZY/article/details/119024992
- https://www.anquanke.com/post/id/150458
- https://segmentfault.com/a/1190000046501823
- https://kb.fit2cloud.com/?p=ccc949a7-ff35-45d4-a0c5-b11d3a0f0d43
- https://outpost24.com/blog/exploiting-permissive-cors-configurations/
- https://gitbook.cdxiaodong.life/web-ying-yong-an-quan/cors-misconfiguration
- https://www.cnblogs.com/pursue-security/p/15303459.html
- https://portswigger.net/web-security/cors/lab-breaking-https-attack
- https://github.com/gofiber/fiber/security/advisories/GHSA-fmg4-x8pw-hjhg
- https://www.tenable.com/plugins/was/98983
---

# insecure-cors-configuration: 不安全的 CORS 配置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nah4Di_l6xLOn02JNUpPJTE7guz2humlQonacuyOr7GoxbSNKukxR1fwrT-lsB-hapFxnmBd62Noe5Nzl6IKVByP5-g99GC9C9qR4CyIFsjF8ho) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：insecure-cors-configuration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

1. HTTP头只能说明请求来自一个特定的域，但是并不能保证这个事实。因为HTTP头可以被伪造。所以未经身份验证的跨域请求应该永远不会被信任。如果一些重要的功能需要暴露或者返回敏感信息，应该需要验证SessionID。2. 恶意跨域请求，即便页面只允许来自某个信任网站的请求，但是它也会收到大量来自其他域的跨域请求。这些请求有时可能会被用于执行应用层面的DDOS攻击，并不应该被应用来处理。3. 内部信息泄漏，假定一个内部站点开启了CORS，如果内部网络的用户访问了恶意网站，恶意网站可以通过CORS（跨域请求）来获取到内部站点的内容.修补建议1. 配置白名单，只允许特定的Access-Control-Allow-Origin头，并拒绝白名单以外的域名进行访问；2. 配置Access-Control-Allow-Origin为*号，此时虽然允许任意域名访问，但是设置为*号后，会导致cors漏洞无法造成实际危害；3. 通过多种条件屏蔽掉非法的请求，例如HTTP头、参数等；如果使用了反向代理等功能，则需要配置在最里层的中间件；

## PoC

```yaml
id: insecure-cors-configuration

info:
  name: 不安全的 CORS 配置漏洞
  author: daffainfo
  severity: medium
  verified: false
  description: |-
    1.	HTTP头只能说明请求来自一个特定的域，但是并不能保证这个事实。因为HTTP头可以被伪造。所以未经身份验证的跨域请求应该永远不会被信任。如果一些重要的功能需要暴露或者返回敏感信息，应该需要验证SessionID。
    2.	恶意跨域请求，即便页面只允许来自某个信任网站的请求，但是它也会收到大量来自其他域的跨域请求。这些请求有时可能会被用于执行应用层面的DDOS攻击，并不应该被应用来处理。
    3.	内部信息泄漏，假定一个内部站点开启了CORS，如果内部网络的用户访问了恶意网站，恶意网站可以通过CORS（跨域请求）来获取到内部站点的内容.
    修补建议
    1. 配置白名单，只允许特定的Access-Control-Allow-Origin头，并拒绝白名单以外的域名进行访问；
    2. 配置Access-Control-Allow-Origin为*号，此时虽然允许任意域名访问，但是设置为*号后，会导致cors漏洞无法造成实际危害；
    3. 通过多种条件屏蔽掉非法的请求，例如HTTP头、参数等；如果使用了反向代理等功能，则需要配置在最里层的中间件；
  tags: cors,configuration,security
  created: 2024/01/16

set:
  hosturl: request.url
rules:
  r0:
    request:
      method: GET
      path: /js/
      body: |
        Origin: https://www.example.com
        Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
        Accept-Encoding: gzip,deflate,br
        Host: "{{hosturl}}"
        Connection: Keep-alive
    expression: response.status == 404 && response.headers["content-type"].contains("text/plain") && response.headers["access-control-allow-credentials"].contains("true") && response.headers["access-control-allow-origin"].contains("https://www.example.com")
expression: r0()
```

独立文件：[`pocs/2025/2025_insecure-cors-configuration-不安全的-cors-配置漏洞.yaml`](../../pocs/2025/2025_insecure-cors-configuration-不安全的-cors-配置漏洞.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/insecure-cors-configuration.yaml
- https://nosec.org/m/share/2440.html
- https://research.qianxin.com/archives/290
- https://zhuanlan.zhihu.com/p/86626693
- https://www.cnblogs.com/wenyoudo/p/14862701.html
- https://yinwc.github.io/2020/11/20/%E6%B7%B1%E5%85%A5%E7%90%86%E8%A7%A3CORS%E6%BC%8F%E6%B4%9E/
- https://comate.baidu.com/zh/page/b2y8sdpetny
- https://blog.csdn.net/BHSZZY/article/details/119024992
- https://www.anquanke.com/post/id/150458
- https://segmentfault.com/a/1190000046501823
- https://kb.fit2cloud.com/?p=ccc949a7-ff35-45d4-a0c5-b11d3a0f0d43
- https://outpost24.com/blog/exploiting-permissive-cors-configurations/
- https://gitbook.cdxiaodong.life/web-ying-yong-an-quan/cors-misconfiguration
- https://www.cnblogs.com/pursue-security/p/15303459.html
- https://portswigger.net/web-security/cors/lab-breaking-https-attack
- https://github.com/gofiber/fiber/security/advisories/GHSA-fmg4-x8pw-hjhg
- https://www.tenable.com/plugins/was/98983
