package com.learnverse.model;

import jakarta.persistence.*;
import java.util.ArrayList;
import java.util.List;

/** A notebook (Java, Database, React...). Content is loaded from resources/books/*.json at startup. */
@Entity
@Table(name = "books")
public class Book {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true, length = 50)
    private String slug;

    @Column(nullable = false, length = 100)
    private String title;

    @Column(length = 200)
    private String subtitle;

    @Column(length = 20)
    private String color;

    @Column(length = 20)
    private String accent;

    @Column(length = 20)
    private String icon;

    @Column(length = 20)
    private String language;

    private int sortOrder;

    @OneToMany(mappedBy = "book", cascade = CascadeType.ALL, orphanRemoval = true)
    @OrderBy("pageNumber ASC")
    private List<Page> pages = new ArrayList<>();

    public Long getId() { return id; }
    public String getSlug() { return slug; }
    public void setSlug(String slug) { this.slug = slug; }
    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }
    public String getSubtitle() { return subtitle; }
    public void setSubtitle(String subtitle) { this.subtitle = subtitle; }
    public String getColor() { return color; }
    public void setColor(String color) { this.color = color; }
    public String getAccent() { return accent; }
    public void setAccent(String accent) { this.accent = accent; }
    public String getIcon() { return icon; }
    public void setIcon(String icon) { this.icon = icon; }
    public String getLanguage() { return language; }
    public void setLanguage(String language) { this.language = language; }
    public int getSortOrder() { return sortOrder; }
    public void setSortOrder(int sortOrder) { this.sortOrder = sortOrder; }
    public List<Page> getPages() { return pages; }
}
