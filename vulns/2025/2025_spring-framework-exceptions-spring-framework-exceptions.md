---
title: 'spring-framework-exceptions: Spring Framework Exceptions'
cve: ''
severity: 中危
type: ''
vendor: spring
product: spring-framework
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/spring-framework-exceptions.yaml
biupoc_url: https://poc.biu.life/ti/9mf_duL876W4rUy9kesEKlQuxbPPkOPaVPTur7lcJdD5rFjTJWJoZJyWSjhb1eCYr_pcJk2At3Ob6QZC70we
references:
- https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-exceptionhandler.html
- https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/exceptionhandlers.html
- https://www.baeldung.com/spring-exceptions
- https://www.geeksforgeeks.org/springboot/exception-handling-in-spring-boot/
- https://stackoverflow.com/questions/15484447/using-spring-framework-exceptions-in-the-application-code
- https://www.baeldung.com/spring-security-exceptionhandler
- https://spring.io/blog/2013/11/01/exception-handling-in-spring-mvc
- https://www.geeksforgeeks.org/java/spring-mvc-exception-handling/
---

# spring-framework-exceptions: Spring Framework Exceptions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9mf_duL876W4rUy9kesEKlQuxbPPkOPaVPTur7lcJdD5rFjTJWJoZJyWSjhb1eCYr_pcJk2At3Ob6QZC70we) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：spring-framework
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects suspicious Spring framework exceptions that could indicate exploitation attempts

## PoC

```yaml
id: spring-framework-exceptions

info:
  name: Spring Framework Exceptions
  author: geeknik
  severity: medium
  description: Detects suspicious Spring framework exceptions that could indicate exploitation attempts
  reference:
    - https://docs.spring.io/spring-security/site/docs/current/apidocs/overview-tree.html
  tags: file,logs,spring
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: exception
        part: body
        regex:
          - 'AccessDeniedException'
          - 'CsrfException'
          - 'InvalidCsrfTokenException'
          - 'MissingCsrfTokenException'
          - 'CookieTheftException'
          - 'InvalidCookieException'
          - 'RequestRejectedException'
# digest: 490a00463044022036e09a4af41aa5b148276eaf4bf073c1a02a6eb8e18424a9d3c977b3758eeefb0220743813506a59c636faec868dc4bee0090e42f97b797a09d58c3c464f5abf0b71:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_spring-framework-exceptions-spring-framework-exceptions.yaml`](../../pocs/2025/2025_spring-framework-exceptions-spring-framework-exceptions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/spring-framework-exceptions.yaml
- https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-exceptionhandler.html
- https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet/exceptionhandlers.html
- https://www.baeldung.com/spring-exceptions
- https://www.geeksforgeeks.org/springboot/exception-handling-in-spring-boot/
- https://stackoverflow.com/questions/15484447/using-spring-framework-exceptions-in-the-application-code
- https://www.baeldung.com/spring-security-exceptionhandler
- https://spring.io/blog/2013/11/01/exception-handling-in-spring-mvc
- https://www.geeksforgeeks.org/java/spring-mvc-exception-handling/
