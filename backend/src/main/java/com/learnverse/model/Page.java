package com.learnverse.model;

import jakarta.persistence.*;

/** One page of a notebook = one concept: short idea, visual flow, code, and its output. */
@Entity
@Table(name = "pages", uniqueConstraints = @UniqueConstraint(columnNames = {"book_id", "page_number"}))
public class Page {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "book_id")
    private Book book;

    @Column(name = "page_number", nullable = false)
    private int pageNumber;

    @Column(nullable = false, length = 150)
    private String title;

    /** e.g. "Java 8 (2014)" */
    @Column(length = 60)
    private String version;

    @Column(length = 1000)
    private String concept;

    /** Visual flow steps joined with " | " */
    @Column(length = 500)
    private String flow;

    @Column(length = 20)
    private String language;

    @Column(length = 4000)
    private String code;

    @Column(length = 3000)
    private String output;

    /** "terminal" or "browser" */
    @Column(length = 20)
    private String outputType;

    /** "basic" (guests), "advanced" (logged-in users) or "expert" (approved users) */
    @Column(name = "page_level", length = 20)
    private String level;

    /** "Learn more" links as a JSON array: [{"title": "...", "url": "https://..."}] */
    @Column(length = 2000)
    private String refs;

    public Long getId() { return id; }
    public Book getBook() { return book; }
    public void setBook(Book book) { this.book = book; }
    public int getPageNumber() { return pageNumber; }
    public void setPageNumber(int pageNumber) { this.pageNumber = pageNumber; }
    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }
    public String getVersion() { return version; }
    public void setVersion(String version) { this.version = version; }
    public String getConcept() { return concept; }
    public void setConcept(String concept) { this.concept = concept; }
    public String getFlow() { return flow; }
    public void setFlow(String flow) { this.flow = flow; }
    public String getLanguage() { return language; }
    public void setLanguage(String language) { this.language = language; }
    public String getCode() { return code; }
    public void setCode(String code) { this.code = code; }
    public String getOutput() { return output; }
    public void setOutput(String output) { this.output = output; }
    public String getOutputType() { return outputType; }
    public void setOutputType(String outputType) { this.outputType = outputType; }
    public String getLevel() { return level == null ? "basic" : level; }
    public void setLevel(String level) { this.level = level; }
    public String getRefs() { return refs; }
    public void setRefs(String refs) { this.refs = refs; }
}
